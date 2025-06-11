import os
import json
import random
from tqdm import tqdm

from llm import OpenAILLM
from agent import SoftCritiqueAgent


if __name__ == '__main__':
    with open('api_key.txt', 'r', encoding='utf-8') as f:
        api_key = f.read()

    formal_json = 'test_results/minif2f_test/Qwen2.5-7B-Instruct_fs.json'
    formal_language = 'Isabelle/HOL'
    openai_model = 'gpt-4.1-mini'
    fl = 'isabelle'

    with open(formal_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    random.seed(0)
    selected_keys = sorted(random.sample(list(json_dic.keys()), 50), key=int)
    aspects = ['pre_arg_structure', 'quantification', 'formula', 'relation',
               'concept', 'constant', 'operator',
               'conciseness', 'logical_consistency']

    result_json = os.path.join(f'test_results/minif2f_test/robustness_{fl}.json')

    if os.path.exists(result_json):
        with open(result_json, 'r', encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = {}
        for i in range(3):
            res[str(i)] = {}
            for t in [0.2, 0.4, 0.6, 0.8, 1.0]:
                res[str(i)][str(t)] = {}

    for i in range(3):
        for t in [0.2, 0.4, 0.6, 0.8, 1.0]:
            gpt = OpenAILLM(api_key=api_key, model=openai_model, temperature=t)
            agents_soft = {}
            for aspect in aspects:
                with open(os.path.join('aspects', f'{aspect}.txt'), 'r', encoding='utf-8') as f:
                    agents_soft[aspect] = SoftCritiqueAgent(
                        llm=gpt, formal_language=formal_language, aspect_description=f.read())

            for key in tqdm(selected_keys):
                try:
                    temp = res[str(i)][str(t)][key]
                except KeyError:
                    temp = {'latex': json_dic[key]['latex'], fl: json_dic[key][fl]}
                informal = temp['latex']
                formal = temp[fl]
                for aspect in aspects:
                    if aspect not in temp.keys():
                        aspect_evaluation, _ = agents_soft[aspect](
                            informal_statement=informal,
                            formalization=formal)
                        temp[aspect] = aspect_evaluation
                res[str(i)][str(t)][key] = temp
                with open(result_json, 'w', encoding='utf-8') as f:
                    json.dump(res, f, ensure_ascii=False, indent=4)
