import os
import json


for d in ['minif2f', 'proofnet']:
    if not os.path.exists(d):
        os.mkdir(d)
    with open(f'../datasets/{d}_valid.json', 'r', encoding='utf-8') as f:
        res = json.load(f)

    all_latex = ''
    keys = list(res.keys())
    for i in range(len(keys)):
        if not os.path.exists(f'{d}/{i}'):
            os.mkdir(f'{d}/{i}')
        key = keys[i]

        nl_statement = res[key]['latex']
        with open(f'{d}/{i}/nl.tex', 'w', encoding='utf-8') as f:
            f.write(f'Theorem\n\n{nl_statement}')

        all_latex += f'ID: {i}\n\n{nl_statement}\n\n'

        with open(f'{d}/{i}/fl.lean', 'w', encoding='utf-8') as f:
            f.write(res[key]['lean4'])

        if os.path.exists(f'{d}/{i}/anno.json'):
            continue
        anno = {'correct': None}
        with open(f'{d}/{i}/anno.json', 'w', encoding='utf-8') as f:
            json.dump(anno, f, ensure_ascii=False, indent=4)

    with open(f'{d}/all.tex', 'w', encoding='utf-8') as f:
        f.write(all_latex)
