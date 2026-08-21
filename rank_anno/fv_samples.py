import os
import json
import argparse
import ast

from tqdm import tqdm
from agent import HardCritiqueAgent


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Soft Critique')
    parser.add_argument('--formal_json', default='minif2f_annos.json',
                        help='json file that stores formal codes')
    args = parser.parse_args()

    formal_json = args.formal_json
    if not os.path.exists(formal_json[:-5]):
        os.makedirs(formal_json[:-5])
    agent_hard = HardCritiqueAgent(
        name='theorem prover',
        formal_language='Lean4',
        file_dir=formal_json[:-5])

    with open(formal_json, 'r', encoding='utf-8') as f:
        res = json.load(f)

    for key in tqdm(res.keys()):
        for src in ['human', 'gpt-4.1', 'qwen-2.5']:
            if 'FV' not in res[key][src].keys():
                code = res[key][src]['fl']
                file_prefix = f'{key}_{src}'
                agent_hard(formalization=code, file_prefix=file_prefix)

                code_path = os.path.join(formal_json[:-5], f'{file_prefix}.lean')
                error_log_path = os.path.join(formal_json[:-5], f'{file_prefix}.error.log')
                with open(code_path, 'r', encoding='utf-8') as f:
                    code = f.read()
                with open(error_log_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                correctness = lines[0].split()[-1]
                error_details = ast.literal_eval(lines[2][len('errors details: '):])

                res[key][src]['FV'] = {'score': 1 if correctness == 'True' else 0,
                                       'error_details': error_details}

        with open(formal_json, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=4)
