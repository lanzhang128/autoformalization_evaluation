import os
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

if __name__ == '__main__':
    aspects = ['pre_arg_structure', 'quantification', 'formula', 'relation',
               'concept', 'constant', 'operator',
               'syntax_validity', 'referential_completeness', 'type_match',
               'conciseness', 'logical_consistency']
    isabelle = {aspect: [] for aspect in aspects}
    lean = {aspect: [] for aspect in aspects}

    for root, _, files in os.walk('test_results'):
        for file in files:
            if file.endswith('stat.json') and file.startswith('gpt-4.1-mini'):
                if file.endswith('isabelle.stat.json'):
                    isa_state = True
                else:
                    isa_state = False
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    stat = json.load(f)
                for aspect in aspects:
                    valid = stat[aspect]['valid'].split()
                    invalid = stat[aspect]['invalid'].split()
                    temp = np.zeros(len(valid) + len(invalid))
                    temp[np.array(valid, dtype=int)] = 1
                    if isa_state:
                        isabelle[aspect].append(temp)
                    else:
                        lean[aspect].append(temp)

    obs = {'isabelle': [], 'lean': []}
    for aspect in aspects:
        obs['isabelle'].append(np.hstack(isabelle[aspect]))
        obs['lean'].append(np.hstack(lean[aspect]))

    all_coef = np.diag(-np.ones(len(aspects)))
    for key in obs.keys():
        coef = np.corrcoef(np.vstack(obs[key]))
        if key == 'isabelle':
            all_coef += np.tril(coef)
        else:
            all_coef += np.triu(coef)
        plt.rcParams['font.family'] = 'Times New Roman'
        plt.rcParams['font.size'] = 32
        fig, ax = plt.subplots(figsize=(20, 12))
        ax = sns.heatmap(coef, ax=ax, annot=True, cbar=False, cmap='coolwarm', fmt='.2f', center=0.5)
        ax.xaxis.set_ticklabels(range(1, 1 + len(aspects)))
        ax.yaxis.set_ticklabels(aspects, rotation=0)
        #ax.yaxis.set_ticklabels(aspects[::-1])
        ax.set_title('Isabelle \\ Lean4')
        plt.tight_layout(pad=0.1)
        plt.savefig(f'prop_coef.png')
        plt.close()
