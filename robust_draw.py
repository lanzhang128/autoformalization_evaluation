import os
import json
import numpy as np
from correlation import judge_value
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


if __name__ == '__main__':
    fl = 'isabelle'
    formal_json = 'test_results/minif2f_test/Qwen2.5-7B-Instruct_fs.json'
    aspects = ['LP', 'MC', 'FV', 'FQ']
    match_dic = {
        'LP': ['pre_arg_structure', 'quantification', 'formula', 'relation'],
        'MC': ['concept', 'constant', 'operator'],
        'FQ': ['conciseness', 'logical_consistency']
    }

    result_json = os.path.join(f'test_results/minif2f_test/robustness_{fl}.json')

    with open(result_json, 'r', encoding='utf-8') as f:
        res = json.load(f)

    metrics = {}

    for i in range(3):
        metrics[i] = {}
        for t in [0.2, 0.4, 0.6, 0.8, 1.0]:
            metrics[i][t] = {a: [] for a in aspects}
            for key in res[str(i)][str(t)].keys():
                for a in aspects:
                    if a != 'FV':
                        score = 0
                        for _ in match_dic[a]:
                            judgement = judge_value(res[str(i)][str(t)][key][_])
                            if judgement is None:
                                print(f'{i} {t} {key} {_}')
                                exit()
                            score += judgement / len(match_dic[a])
                        metrics[i][t][a].append(score)
                    else:
                        with open(os.path.join(formal_json[:-5], f'{fl}_{key}.error.log'), 'r',
                                  encoding='utf-8') as f:
                            correctness = f.readlines()[0].split()[2]
                        assert correctness in ['True', 'False']
                        if correctness == 'True':
                            metrics[i][t][a].append(1)
                        else:
                            metrics[i][t][a].append(0)

    w = np.array([0.25, 0.25, 0.25, 0.25])
    for i in range(3):
        for t in [0.2, 0.4, 0.6, 0.8, 1.0]:
            X = []
            for a in aspects:
                X.append(metrics[i][t][a])
            metrics[i][t]['OA'] = np.vstack(X).T @ w

            for key in metrics[i][t].keys():
                metrics[i][t][key] = np.mean(metrics[i][t][key])

    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 40
    fig, ax = plt.subplots(figsize=(16, 8))
    colors = ['blue', 'green', 'red', 'orange', 'purple']
    aspects = ['LP', 'MC', 'FQ','OA']

    for i in range(len(aspects)):
        a = aspects[i]
        x = np.array([0.2, 0.4, 0.6, 0.8, 1.0])
        y = []
        yerr = []
        for t in [0.2, 0.4, 0.6, 0.8, 1.0]:
            y.append(np.mean([metrics[_][t][a] for _ in range(3)]))
            yerr.append(np.std([metrics[_][t][a] for _ in range(3)]))
        y, yerr = 100*np.array(y), 100*np.array(yerr)

        ax.errorbar(x, y, yerr=yerr, color=colors[i], capsize=5, label=a, lw=3)
        ax.set_xticks(x)
        ax.set_ylim((65, 95))
        ax.set_xlabel('Temperature')
        ax.set_ylabel(f'Score (%)')
        ax.spines[['right', 'top']].set_visible(False)
        #ax.yaxis.set_major_locator(MultipleLocator(1))
        ax.grid(axis='y', linestyle='--', dashes=[10, 10])
    ax.legend(markerscale=1.0, loc='upper center', ncols=len(aspects), fontsize=40)
    plt.tight_layout(pad=0.0)
    plt.savefig(f'figures/robust.pdf')
    plt.close()
