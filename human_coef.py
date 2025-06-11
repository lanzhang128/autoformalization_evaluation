import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FV', 'FQ', 'OA']
    all_coef = np.diag(-np.ones(5))
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 32
    for fl in ['isabelle', 'lean4']:
        dir_name = f'subset_{fl}'
        stats = {a: [] for a in aspects}
        for fo in ['gt', 'zs']:
            df = pd.read_csv(os.path.join(dir_name, f'anno_{fo}.csv'))
            for a in aspects:
                stats[a].append(df[a].array)
        for a in aspects:
            stats[a] = np.hstack(stats[a])
        aspects = list(stats.keys())
        values = [stats[a] for a in aspects]
        coef = np.corrcoef(np.vstack(values))
        if fl == 'isabelle':
            all_coef += np.tril(coef)
        else:
            all_coef += np.triu(coef)

    _, ax = plt.subplots(figsize=(7, 7))
    ax = sns.heatmap(all_coef, ax=ax, annot=True, cbar=False, cmap='coolwarm', fmt='.2f', center=0)
    ax.xaxis.set_ticklabels(aspects)
    ax.yaxis.set_ticklabels(aspects, rotation=0)
    ax.set_title('Isabelle \\ Lean4')
    plt.tight_layout(pad=0.1)
    plt.savefig(f'human_coef.png')
    plt.close()
