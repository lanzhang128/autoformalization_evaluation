import os
import json
import argparse

from tqdm import tqdm

from llm import OpenAILLM, HuggingFaceLLM
from agent import SoftCritiqueAgent

from agent.agent_utils import extract_judgement


def judge_step(llm, nl_statement, fl_code, aspect_description, error_details):
    fl = 'Lean4'
    if aspect_description != 'OA-TP':
        agent_soft = SoftCritiqueAgent(
            llm=llm, formal_language=fl,
            aspect_description=aspect_description)
        aspect_evaluation, _ = agent_soft(
            informal_statement=nl_statement,
            formalization=fl_code)
        return aspect_evaluation
    else:
        basic_system_prompt = (
            'You are an expert in formal language {formal_language}.\n'
            'You will be given a mathematical statement written in natural language and LaTeX symbols.\n'
            'You will also be given a formal code which attempted to describe the given mathematical '
            'statement in {formal_language}, along with its syntactic correctness.\n'
            'Your task is to evaluate the formal code following this criteria: {'
            '\\textbf{Overall Assessment (OA)}\n'
            'What would you rate this formal code as the formalization of the natural language statement?\n'
            '\\textbf{5}: Perfect formalization – fully accurate and complete with no issues.\n'
            '\\textbf{4}: Good formalization – minor flaws are present, but they are easy to fix.\n'
            '\\textbf{3}: Acceptable formalization – captures the intent but may require some time and effort to '
            'correct.\n'
            '\\textbf{2}: Flawed formalization – contains major issues that require significant time and effort to '
            'correct.\n'
            '\\textbf{1}: Poor formalization – completely fails to reflect the intended meaning of the natural '
            'language statement.\n'
            '}\n'
            'Your need to give two things about your evaluation:\n'
            '1. the specific score of overall assessment. This should be an integer in {1,2,3,4,5}.\n'
            '2. the detailed explanation of your judgement.\n'
            'You should wrap your final results in a way illustrated as the following:\n'
            '%%%%%%%%%%\n'
            'Explanation: Your Detailed Explanation\n'
            'Assessment: Your 5-scale assessment\n'
            '%%%%%%%%%%\n'
            'Strictly follow the instructions that have been claimed.\n'
        )

        basic_user_prompt = (
            'Natural language statement: {{nl_statement}}\n'
            '{formal_language} formal code of the statement: {{formal}}\n'
            'Here are some feedbacks about the formal code which can be used to help your task: {{feedback}}\n'
        )

        system_prompt = basic_system_prompt.replace('{formal_language}', fl)
        user_prompt = basic_user_prompt.replace('{formal_language}', fl)

        temp = '\n'.join(error_details)

        if len(temp) > 10000:
            temp = temp[:10000]
        elif len(temp) == 0:
            temp = 'the formal code does not produce any error'

        feedback = (f'According to the theorem prover, the error details of the provided formal code '
                    f'are:\n{temp}\n\n')

        messages = [{'role': 'system', 'content': system_prompt}]
        user_content = user_prompt.replace('{nl_statement}', nl_statement)
        user_content = user_content.replace('{formal}', fl_code)
        user_content = user_content.replace('{feedback}', feedback)
        messages.append({'role': 'user', 'content': user_content})

        return extract_judgement(llm.generate(messages))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Soft Critique')
    parser.add_argument('--formal_json', default='annos.json',
                        help='json file that stores formal codes')
    parser.add_argument('--aspects', nargs='+', default=['concept', 'constant', 'operator'],
                        help='aspects of interest')
    parser.add_argument('--model_name', default='gpt-4.1-mini', help='name of the LLM')
    parser.add_argument('--api_key_file', default='./api_key.txt')
    args = parser.parse_args()

    model_name = args.model_name
    if 'gpt' in model_name:
        with open(args.api_key_file, 'r', encoding='utf-8') as f:
            api_key = f.read().rstrip()
        llm = OpenAILLM(
            api_key=api_key,
            model=model_name,
            max_tokens=2000
        )
    else:
        llm = HuggingFaceLLM(
            model_id=model_name,
            max_new_tokens=2000)

    with open(args.formal_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    result_json = args.formal_json[:-5] + '_eval.json'
    if os.path.exists(result_json):
        with open(result_json, 'r', encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = {}

    for aspect in args.aspects:
        if aspect == 'OA-TP':
            aspect_description = 'OA-TP'
        else:
            with open(os.path.join('../aspects', f'{aspect}.txt'), 'r', encoding='utf-8') as f:
                aspect_description = f.read()
        for key in tqdm(json_dic.keys()):
            nl_statement = json_dic[key]['nl']
            if key not in res:
                res[key] = {'human': {}, 'gpt-4.1': {}, 'qwen-2.5': {}}
            for src in res[key].keys():
                if model_name not in res[key][src].keys():
                    res[key][src][model_name] = {}
                if aspect in res[key][src][model_name].keys():
                    continue
                else:
                    judgment = judge_step(llm=llm,
                                          nl_statement=nl_statement,
                                          fl_code=json_dic[key][src]['fl'],
                                          aspect_description=aspect_description,
                                          error_details=json_dic[key][src]['FV']['error_details'])

                    res[key][src][model_name][aspect] = judgment
                    with open(result_json, 'w', encoding='utf-8') as f:
                        json.dump(res, f, ensure_ascii=False, indent=4)
