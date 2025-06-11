import os
import json
import argparse

from tqdm import tqdm

from llm import OpenAILLM
from agent import SoftCritiqueAgent


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Soft Critique')
    parser.add_argument('--formal_json', default='datasets/minif2f_valid.json',
                        help='json file that stores formal codes')
    parser.add_argument('--aspects', nargs='+', default=['concept', 'constant', 'operator'],
                        help='aspects of interest')
    parser.add_argument('--formal_language', default='Isabelle/HOL', help='formal language')
    parser.add_argument('--openai_model', default='gpt-4.1-mini', help='openai model name')
    args = parser.parse_args()

    with open('api_key.txt', 'r', encoding='utf-8') as f:
        api_key = f.read()

    gpt = OpenAILLM(api_key=api_key, model=args.openai_model)

    agents_soft = {}
    for aspect in args.aspects:
        with open(os.path.join('aspects', f'{aspect}.txt'), 'r', encoding='utf-8') as f:
            agents_soft[aspect] = SoftCritiqueAgent(
                llm=gpt, formal_language=args.formal_language,
                aspect_description=f.read())

    with open(args.formal_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    if args.formal_language == 'Isabelle/HOL':
        tp = 'isabelle'
    elif args.formal_language == 'Lean4':
        tp = 'lean4'
    else:
        raise ValueError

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
                               f'{args.openai_model}_{os.path.basename(args.formal_json)[:-5]}_{tp}.json')

    if os.path.exists(result_json):
        with open(result_json, 'r', encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = {}

    for key in tqdm(json_dic.keys()):
        try:
            temp = res[key]
        except KeyError:
            temp = {'latex': json_dic[key]['latex'], tp: json_dic[key][tp]}

        informal = temp['latex']
        formal = temp[tp]

        for aspect in args.aspects:
            if aspect not in temp.keys():
                aspect_evaluation, _ = agents_soft[aspect](
                    informal_statement=informal,
                    formalization=formal)
                temp[aspect] = aspect_evaluation

        res[key] = temp

        with open(result_json, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=4)
