import json
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from scipy.stats import pointbiserialr


def judge_value(text):
    judgement = re.findall('Judgement: (True|False)', text, flags=re.DOTALL)
    if judgement:
        correctness = judgement[-1].split()[-1]
        if correctness == 'True':
            return 1
        else:
            return 0
    else:
        return 0


def oa_value(text):
    score = re.findall('Assessment: [1-5]', text, flags=re.DOTALL)
    if score:
        score = int(score[-1].split()[-1])
    else:
        score = re.findall(r'\$\\boxed\{[1-5]\}\$', text, flags=re.DOTALL)
        if score:
            score = int(score[-1].split('{')[-1][0])
        else:
            score = 1
    return score


if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FQ', 'FV', 'OA']
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 32

    res = {}
    for model in ['gpt-4.1-mini', 'gpt-4.1', 'Qwen2.5-Coder-7B-Instruct']:
        res[model] = {}
        for fl in ['isabelle', 'lean4']:
            res[model][fl] = {'gt': {}, 'zs': {}}
            for d in ['minif2f', 'proofnet']:
                if d == 'proofnet' and fl == 'isabelle':
                    continue
                with open(f'test_results/{d}_valid/{model}_{d}_valid_{fl}.json', 'r', encoding='utf-8') as f:
                    res[model][fl]['gt'][d] = json.load(f)
                with open(f'test_results/{d}_valid/{model}_gpt-4.1_zs_{fl}.json', 'r', encoding='utf-8') as f:
                    res[model][fl]['zs'][d] = json.load(f)

    judge = {'human': {}, 'gpt-4.1-mini': {}, 'gpt-4.1': {}, 'Qwen2.5-Coder-7B-Instruct': {}}
    match_dic = {
        'LP': 'logical_preservation',
        'MC': 'mathematical_consistency',
        'FQ': 'formal_quality',
        'OA': 'OA-TP'
    }

    for fl in ['isabelle', 'lean4']:
        for m in judge.keys():
            judge[m][fl] = {a: [] for a in aspects}
        dir_name = f'human_anno/subset_{fl}'
        for fo in ['gt', 'zs']:
            df = pd.read_csv(os.path.join(dir_name, f'anno_{fo}.csv'))
            for _, row in df.iterrows():
                if row['OA'] != 5:
                    d, key = row['Key'].split('_')
                    for a in aspects:
                        judge['human'][fl][a].append(row[a])
                        for m in res.keys():
                            if a == 'FV':
                                judge[m][fl][a].append(row[a])
                            elif a == 'OA':
                                judge[m][fl][a].append(oa_value(res[m][fl][fo][d][key][match_dic[a]]))
                            else:
                                judge[m][fl][a].append(judge_value(res[m][fl][fo][d][key][match_dic[a]]))

    for model in judge.keys():
        all_coef = np.diag(-np.ones(5))
        for fl in ['isabelle', 'lean4']:
            values = [judge[model][fl][a] for a in aspects]
            coef = np.corrcoef(np.vstack(values))
            coef2 = pointbiserialr(values[0], values[1])
            if fl == 'lean4':
                all_coef += np.tril(coef)
            else:
                all_coef += np.triu(coef)

        _, ax = plt.subplots(figsize=(7, 7))
        ax = sns.heatmap(all_coef, ax=ax, annot=True, cbar=False, cmap='coolwarm', fmt='.2f', center=0)
        ax.xaxis.set_ticklabels(aspects)
        ax.yaxis.set_ticklabels(aspects, rotation=0)
        #ax.set_title('Lean4 \\ Isabelle')
        plt.tight_layout(pad=0.1)
        plt.savefig(f'figures/{model}_coef.pdf')
        plt.close()
