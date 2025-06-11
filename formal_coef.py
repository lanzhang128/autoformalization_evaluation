import os
import json
import numpy as np
from utils import judge_value
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import cohen_kappa_score


if __name__ == '__main__':
    stats = {}
    for fl in ['isabelle', 'lean4']:
        stats[fl] = {'TP': [],
                     'gpt-4.1':  [],
                     'gpt-4.1-mini':  [],
                     'gpt-4.1-mini oap':  []}

    match_dic = {
        'gpt-4.1': ['formal_validity'],
        'gpt-4.1-mini': ['formal_validity'],
        'gpt-4.1-mini oap': ['syntax_validity', 'referential_completeness', 'type_match']
        }

    res = {}
    for fl in ['isabelle', 'lean4']:
        res[fl] = {}
        for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
            with open(f'test_results/minif2f_valid/{m.split()[0]}_gpt-4.1_zs_{fl}.json', 'r', encoding='utf-8') as f:
                res[fl][m] = json.load(f)

    for fl in ['isabelle', 'lean4']:
        for m in ['gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']:
            for key in res[fl][m].keys():
                state = 1
                for a in match_dic[m]:
                    judgement = judge_value(res[fl][m][key][a])
                    if judgement is None:
                        print(f'{m} {a} {key}')
                        exit()
                    if judgement == 0:
                        state = 0
                stats[fl][m].append(state)

                if m == 'gpt-4.1':
                    with open(f'test_results/minif2f_valid/gpt-4.1_zs/{fl}_{key}.error.log', 'r', encoding='utf-8') as f:
                        correctness = f.readlines()[0].split()[2]
                    assert correctness in ['True', 'False']
                    stats[fl]['TP'].append(1 if correctness == 'True' else 0)

    keys = ['TP', 'gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-mini oap']
    names = ['TP', 'GD', 'GMD', 'GMO']
    all_coef = np.diag(-np.ones(len(names)))
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 32

    for fl in ['isabelle', 'lean4']:
        kappas = np.zeros((len(names), len(names)))
        for i in range(len(names)):
            for j in range(len(names)):
                kappas[i][j] = cohen_kappa_score(stats[fl][keys[i]], stats[fl][keys[j]])

        if fl == 'isabelle':
            all_coef += np.tril(kappas)
        else:
            all_coef += np.triu(kappas)

    _, ax = plt.subplots(figsize=(6, 6))
    ax = sns.heatmap(all_coef, ax=ax, annot=True, cbar=False, cmap='coolwarm', fmt='.2f', center=0)
    ax.xaxis.set_ticklabels(names)
    ax.yaxis.set_ticklabels(names, rotation=0)
    ax.set_title('Isabelle \\ Lean4')
    plt.tight_layout(pad=0.1)
    plt.savefig(f'formal_coef.png')
    plt.close()
