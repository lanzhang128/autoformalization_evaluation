import os
import json
import argparse

from tqdm import tqdm

from llm import OpenAILLM, HuggingFaceLLM
from agent import AutoformalizationAgent


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Autoformalization')
    parser.add_argument('--test_json', default='datasets/minif2f_test.json',
                        help='json file that stores formal codes')
    parser.add_argument('--mode', type=int, default=1,
                        help='prompt mode:\n0 zero-shot\n1 few-shot')
    parser.add_argument('--formal_languages', nargs='+', default=['Isabelle/HOL', 'Lean4'], help='formal languages')
    parser.add_argument('--model_name', default='gpt-4.1-mini', help='openai model name')
    parser.add_argument('--api_key_file', default='./api_key.txt')
    args = parser.parse_args()

    model_name = args.model_name
    if 'gpt' in model_name:
        with open(args.api_key_file, 'r', encoding='utf-8') as f:
            api_key = f.read().rstrip()
        llm = OpenAILLM(
            api_key=api_key,
            model=model_name
        )
    else:
        llm = HuggingFaceLLM(model_id=model_name)

    agents_auto = {}
    for formal_language in args.formal_languages:
        agents_auto[formal_language] = AutoformalizationAgent(
            llm=llm, formal_language=formal_language)

    with open(args.test_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    if 'minif2f' in args.test_json:
        shot_json = 'datasets/minif2f_shot.json'
    elif 'proofnet' in args.test_json:
        shot_json = 'datasets/proofnet_shot.json'
    else:
        shot_json = None

    informal_formal_pairs = {'isabelle': [], 'lean4': []}
    if shot_json is not None:
        with open(shot_json, 'r', encoding='utf-8') as f:
            shot_dic = json.load(f)
        for key in shot_dic.keys():
            latex = shot_dic[key]['latex']
            if 'isabelle' in shot_dic[key].keys():
                informal_formal_pairs['isabelle'].append([latex, shot_dic[key]['isabelle']])
            if 'lean4' in shot_dic[key].keys():
                informal_formal_pairs['lean4'].append([latex, shot_dic[key]['lean4']])

    result_json = os.path.join('test_results', os.path.basename(args.test_json)[:-5], model_name.split('/')[-1])

    if args.mode == 0:
        result_json += '_zs.json'
    elif args.mode == 1:
        result_json += '_fs.json'
        if shot_json is None:
            raise ValueError('shot_json is incorrect.')
    else:
        raise ValueError('Please provide a correct mode.')

    if os.path.exists(result_json):
        with open(result_json, 'r', encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = {}

    for key in tqdm(json_dic.keys()):
        if key not in res.keys():
            informal = json_dic[key]['latex']
            res[key] = {'latex': informal}
            for formal_language in args.formal_languages:
                if formal_language == 'Isabelle/HOL':
                    tp = 'isabelle'
                elif formal_language == 'Lean4':
                    tp = 'lean4'
                else:
                    raise ValueError('Please provide a correct formal language.')

                if args.mode == 0:
                    formal, _ = agents_auto[formal_language](informal_statement=informal)
                elif args.mode == 1:
                    formal, _ = agents_auto[formal_language](
                        informal_statement=informal, informal_formal_pairs=informal_formal_pairs[tp])
                else:
                    raise ValueError('Please provide a correct mode.')

                res[key][tp] = formal

        with open(result_json, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=4)
