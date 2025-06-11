import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             cohen_kappa_score, root_mean_squared_error)
from utils import judge_value

if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FV', 'FQ']
    stats = {}
    for fl in ['isabelle', 'lean4']:
        stats[fl] = {'human': {a: [] for a in aspects},
                     'gpt-4.1': {a: [] for a in aspects},
                     'gpt-4.1-mini': {a: [] for a in aspects},
                     'gpt-4.1-mini oap': {a: [] for a in aspects},
                     'gpt-4.1-mini oap2': {a: [] for a in aspects}}
        stats[fl]['human']['OA'] = []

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
        for fo in ['gt', 'zs']:
            res[fl][fo] = {}
            for d in ['minif2f', 'proofnet']:
                res[fl][fo][d] = {}
                if fo == 'gt':
                    mid_fix = f'{d}_valid'
                else:
                    mid_fix = 'gpt-4.1_zs'
                for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
                    if not (d == 'proofnet' and fl == 'isabelle'):
                        with open(f'test_results/{d}_valid/{m.split()[0]}_{mid_fix}_{fl}.json', 'r', encoding='utf-8') as f:
                            res[fl][fo][d][m] = json.load(f)

    for fl in ['isabelle', 'lean4']:
        for fo in ['gt', 'zs']:
            df = pd.read_csv(f'subset_{fl}/anno_{fo}.csv')
            for index, row in df.iterrows():
                d, key = row['Key'].split('_')
                stats[fl]['human']['OA'].append(row['OA'])
                for a in aspects:
                    stats[fl]['human'][a].append(row[a])

                    for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
                        state = 1
                        for _ in match_dic[m][a]:
                            judgement = judge_value(res[fl][fo][d][m][str(key)][_])
                            if judgement is None:
                                print(f'{m} {a} {d} {key}')
                                exit()
                            if judgement == 0:
                                state = 0
                        stats[fl][m][a].append(state)

                        if m == 'gpt-4.1-mini oap':
                            score = 0
                            for _ in match_dic[m][a]:
                                judgement = judge_value(res[fl][fo][d][m][str(key)][_])
                                score += judgement / len(match_dic[m][a])
                            stats[fl]['gpt-4.1-mini oap2'][a].append(score)

    w = np.array([0.25, 0.19, 0.32, 0.24])
    for fl in ['isabelle', 'lean4']:
        models = ['human', 'gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap', 'gpt-4.1-mini oap2']
        X = {m: [] for m in models}
        for a in aspects:
            y_true = stats[fl]['human'][a]
            for m in models:
                y_pred = stats[fl][m][a]
                if a == 'FV':
                    X[m].append(stats[fl]['human'][a])
                else:
                    X[m].append(y_pred)
                if m != 'gpt-4.1-mini oap2':
                    acc = accuracy_score(y_true, y_pred)
                    p = precision_score(y_true, y_pred)
                    r = recall_score(y_true, y_pred)
                    f1 = f1_score(y_true, y_pred)
                    ck = cohen_kappa_score(y_true, y_pred)
                    cc = np.corrcoef([y_true, y_pred])[0][1]
                    nrmse = root_mean_squared_error(y_true, y_pred) / np.mean(y_true)
                    print(f'{fl} {a} {m}\n{acc:.3f} & {p:.3f} & {r:.3f} '
                          f'& {f1:.3f} & {ck:.3f} & {cc:.3f} & {nrmse:.3f}')

        y_true = (np.array(stats[fl]['human']['OA']) - 1) / 4
        for m in models:
            y_pred = np.vstack(X[m]).T @ w
            cc = np.corrcoef([y_true, y_pred])[0][1]
            nrmse = root_mean_squared_error(y_true, y_pred) / np.mean(y_true)
            print(f'{fl} OA {m} {cc:.3f} & {nrmse:.3f}')
