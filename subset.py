import os
import json
import random
import shutil
import csv
from correlation import judge_value


def random_sample(res_json, k):
    invalid = []
    for key in res_json.keys():
        judgement = judge_value(res_json[key]['overall'])
        if judgement is not None:
            if judgement == 0:
                invalid.append(key)
        else:
            raise ValueError
    invalid = random.sample(invalid, k)
    return sorted(invalid, key=int)


if __name__ == '__main__':
    random.seed(0)
    selected_keys = {'isabelle': {'minif2f': []}, 'lean4': {'minif2f': [], 'proofnet': []}}
    for fl in ['isabelle', 'lean4']:
        k = 50 if fl == 'isabelle' else 25
        for d in selected_keys[fl].keys():
            with open(f'test_results/{d}_valid/gpt-4.1_{d}_valid_{fl}.json', 'r', encoding='utf-8') as f:
                res = json.load(f)
                selected_keys[fl][d] = random_sample(res, k)

    files = {
        'minif2f': {
            'gt': 'datasets/minif2f_valid.json',
            'zs': 'test_results/minif2f_valid/gpt-4.1_zs.json'},
        'proofnet': {
            'gt': 'datasets/proofnet_valid.json',
            'zs': 'test_results/proofnet_valid/gpt-4.1_zs.json'},
    }

    res = {}
    for d in files.keys():
        res[d] = {}
        for fo in files[d].keys():
            with open(files[d][fo], 'r', encoding='utf-8') as f:
                res[d][fo] = json.load(f)

    for fl in ['isabelle', 'lean4']:
        dir_name = f'subset_{fl}'
        for fo in ['gt', 'zs']:
            os.makedirs(os.path.join(dir_name, fo), exist_ok=True)

        latex = ''
        for d in selected_keys[fl].keys():
            for key in selected_keys[fl][d]:
                latex += f'{d} {key}. '
                latex += res[d]['gt'][key]['latex']
                latex += '\n\n\n'

                for fo in ['gt', 'zs']:
                    ext = 'thy' if fl == 'isabelle' else 'lean'
                    shutil.copy2(os.path.join(files[d][fo][:-5], f'{fl}_{key}.{ext}'),
                                 os.path.join(dir_name, fo, f'{d}_{key}.{ext}'))
                    shutil.copy2(os.path.join(files[d][fo][:-5], f'{fl}_{key}.error.log'),
                                 os.path.join(dir_name, fo, f'{d}_{key}.error.log'))

        with open(os.path.join(dir_name, 'nl.tex'), 'w', encoding='utf-8') as f:
            f.write(latex)

        for fo in ['gt', 'zs']:
            with open(os.path.join(dir_name, f'anno_{fo}.csv'), 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Key', 'FV', 'LP', 'MC', 'FQ', 'OA'])
                for d in selected_keys[fl].keys():
                    for key in selected_keys[fl][d]:
                        writer.writerow([f'{d}_{key}', '', '', '', '', ''])
