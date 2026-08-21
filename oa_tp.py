import os
import json
import argparse
import ast
from tqdm import tqdm
from llm import OpenAILLM, HuggingFaceLLM
from agent.agent_utils import extract_judgement


def judge_step(llm, nl_statement, fl_code, error_details, fl):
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
    parser = argparse.ArgumentParser(description='OA-TP')
    parser.add_argument('--formal_json', default='datasets/minif2f_valid.json',
                        help='json file that stores formal codes')
    parser.add_argument('--formal_language', default='Isabelle/HOL', help='formal language')
    parser.add_argument('--model_name', default='gpt-4.1-mini', help='openai model name')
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

    if args.formal_language == 'Isabelle/HOL':
        tp = 'isabelle'
    elif args.formal_language == 'Lean4':
        tp = 'lean4'
    else:
        raise ValueError

    if tp == 'isabelle':
        selected_keys = ['2', '3', '6', '8', '34', '35', '37', '38', '48', '50', '61', '64', '68', '78', '79', '82', '83', '84', '85', '89', '91', '92', '93', '96', '104', '107', '111', '120', '121', '132', '135', '139', '140', '147', '148', '153', '157', '165', '173', '181', '186', '189', '190', '192', '197', '209', '219', '222', '225', '242']
    else:
        if 'minif2f' in args.formal_json:
            selected_keys = ['35', '38', '50', '51', '68', '78', '83', '87', '89', '91', '93', '120', '134', '140', '141', '143', '153', '186', '190', '192', '197', '209', '219', '237', '239']
        else:
            selected_keys = ['4', '11', '15', '19', '22', '28', '29', '36', '44', '52', '55', '66', '83', '86', '96', '103', '107', '116', '118', '129', '150', '151', '157', '175', '180']

    if 'minif2f_valid' in args.formal_json:
        temp = 'minif2f_valid'
    elif 'minif2f_test' in args.formal_json:
        temp = 'minif2f_test'
    elif 'proofnet_valid' in args.formal_json:
        temp = 'proofnet_valid'
    elif 'proofnet_test' in args.formal_json:
        temp = 'proofnet_test'
    else:
        raise ValueError

    result_json = os.path.join('test_results', temp,
                               f'{model_name.split("/")[-1]}_{os.path.basename(args.formal_json)[:-5]}_{tp}.json')

    if os.path.exists(result_json):
        with open(result_json, 'r', encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = {}

    for key in tqdm(selected_keys):
        try:
            temp = res[key]
        except KeyError:
            temp = {'latex': json_dic[key]['latex'], tp: json_dic[key][tp]}

        if 'OA-TP' in temp.keys():
            continue

        informal = temp['latex']
        code_path = os.path.join(args.formal_json[:-5], f'{tp}_{key}')
        if tp == 'isabelle':
            code_path += '.thy'
        else:
            code_path += '.lean'
        error_log_path = os.path.join(args.formal_json[:-5], f'{tp}_{key}.error.log')
        with open(code_path, 'r', encoding='utf-8') as f:
            code = f.read()
        with open(error_log_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        error_details = ast.literal_eval(lines[2][len('errors details: '):])

        temp['OA-TP'] = judge_step(llm=llm,
                                   nl_statement=informal,
                                   fl_code=code,
                                   error_details=error_details,
                                   fl=args.formal_language)

        res[key] = temp

        with open(result_json, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=4)
