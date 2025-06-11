import os
import json
import re
import pandas as pd
import numpy as np
from utils import judge_value

import matplotlib.pyplot as plt
import seaborn as sns

from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from nltk.translate.chrf_score import sentence_chrf
from nltk.metrics.distance import edit_distance

if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FV', 'FQ']
    stats = {}
    metrics = {}
    for fl in ['isabelle', 'lean4']:
        stats[fl] = {'human': {a: [] for a in aspects},
                     'oatp': [],
                     'gpt-4.1': {a: [] for a in aspects},
                     'gpt-4.1-mini': {a: [] for a in aspects},
                     'gpt-4.1-mini oap': {a: [] for a in aspects},
                     'gpt-4.1-mini oap2': {a: [] for a in aspects}}
        stats[fl]['human']['OA'] = []
        metrics[fl] = {'BLEU': [], 'ChrF': [], 'RUBY': []}

    gt = {}
    zs = {}
    for d in ['minif2f', 'proofnet']:
        with open(f'datasets/{d}_valid.json', 'r', encoding='utf-8') as f:
            gt[d] = json.load(f)
        with open(f'test_results/{d}_valid/gpt-4.1_zs.json', 'r', encoding='utf-8') as f:
            zs[d] = json.load(f)

    match_dic = {
        'gpt-4.1': {
            'LP': ['logical_preservation'],
            'MC': ['mathematical_consistency'],
            'FV': ['formal_validity'],
            'FQ': ['formal_quality']},
        'gpt-4.1-mini': {
            'LP': ['logical_preservation'],
            'MC': ['mathematical_consistency'],
            'FV': ['formal_validity'],
            'FQ': ['formal_quality']},
        'gpt-4.1-mini oap': {
            'LP': ['pre_arg_structure', 'quantification', 'formula', 'relation'],
            'MC': ['concept', 'constant', 'operator'],
            'FV': ['syntax_validity', 'referential_completeness', 'type_match'],
            'FQ': ['conciseness', 'logical_consistency'],
        }
    }

    res = {}
    for fl in ['isabelle', 'lean4']:
        res[fl] = {}
        for d in ['minif2f', 'proofnet']:
            res[fl][d] = {}
            for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
                if not (d == 'proofnet' and fl == 'isabelle'):
                    with open(f'test_results/{d}_valid/{m.split()[0]}_gpt-4.1_zs_{fl}.json', 'r',
                              encoding='utf-8') as f:
                        res[fl][d][m] = json.load(f)

    for fl in ['isabelle', 'lean4']:
        with open(f'subset_{fl}/gpt-4.1-judge_fv.json', 'r', encoding='utf-8') as f:
            oatp = json.load(f)
        dir_name = f'subset_{fl}'
        df = pd.read_csv(os.path.join(dir_name, 'anno_zs.csv'))

        for index, row in df.iterrows():
            d, key = row['Key'].split('_')
            stats[fl]['human']['OA'].append(row['OA'])
            response = oatp[f'{d}_{key}_zs']
            score = re.findall('Assessment: [1-5]', response, flags=re.DOTALL)
            stats[fl]['oatp'].append(int(score[-1].split()[-1]))
            for a in aspects:
                stats[fl]['human'][a].append(row[a])

                for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
                    state = 1
                    for _ in match_dic[m][a]:
                        judgement = judge_value(res[fl][d][m][str(key)][_])
                        if judgement is None:
                            print(f'{m} {a} {d} {key}')
                            exit()
                        if judgement == 0:
                            state = 0
                    stats[fl][m][a].append(state)

                    if m == 'gpt-4.1-mini oap':
                        score = 0
                        for _ in match_dic[m][a]:
                            judgement = judge_value(res[fl][d][m][str(key)][_])
                            score += judgement / len(match_dic[m][a])
                        stats[fl]['gpt-4.1-mini oap2'][a].append(score)

            ref = gt[d][str(key)][fl]
            can = zs[d][str(key)][fl]
            metrics[fl]['BLEU'].append(
                sentence_bleu([ref.split()], can.split(), smoothing_function=SmoothingFunction().method1))
            metrics[fl]['ChrF'].append(sentence_chrf(ref, can))
            metrics[fl]['RUBY'].append(1 - edit_distance(ref, can) / max(len(ref), len(can)))

    w = np.array([0.25, 0.19, 0.32, 0.24])
    for fl in ['isabelle', 'lean4']:
        models = ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap', 'gpt-4.1-mini oap2']
        metrics[fl]['human'] = (np.array(stats[fl]['human']['OA']) - 1) / 4
        metrics[fl]['oatp'] = (np.array(stats[fl]['oatp']) - 1) / 4
        for m in models:
            X = []
            for a in aspects:
                if a == 'FV':
                    X.append(stats[fl]['human'][a])
                else:
                    X.append(stats[fl][m][a])
            metrics[fl][m] = np.vstack(X).T @ w

    keys = ['human', 'BLEU', 'ChrF', 'RUBY', 'oatp', 'gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap', 'gpt-4.1-mini oap2']
    names = ['Human', 'BLEU', 'ChrF', 'RUBY', 'OATP', 'GD', 'MD', 'MOA', 'MOW']
    all_coef = np.diag(-np.ones(len(names)))
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 32

    for fl in ['isabelle', 'lean4']:
        coef = np.corrcoef(np.vstack([metrics[fl][k] for k in keys]))
        if fl == 'isabelle':
            all_coef += np.tril(coef)
        else:
            all_coef += np.triu(coef)

    _, ax = plt.subplots(figsize=(14, 14))
    ax = sns.heatmap(all_coef, ax=ax, annot=True, cbar=False, cmap='coolwarm', fmt='.2f', center=0)
    ax.xaxis.set_ticklabels(names)
    ax.yaxis.set_ticklabels(names, rotation=0)
    ax.set_title('Isabelle \\ Lean4')
    plt.tight_layout(pad=0.1)
    plt.savefig(f'metric_coef_with_human.pdf')
    plt.close()
