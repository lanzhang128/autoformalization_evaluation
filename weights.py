import os
import json
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.metrics import root_mean_squared_error
from correlation import judge_value, oa_value


if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FQ', 'FV', 'OA']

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

    rng = np.random.default_rng(2026)
    for fl in ['lean4', 'isabelle']:
        y = (np.array(judge['human'][fl]['OA']) - 1) / 4
        idx = rng.permutation(y.shape[0])
        split = y.shape[0] // 2
        y_val, y_test = y[idx[:split]], y[idx[split:]]
        for model in ['Qwen2.5-Coder-7B-Instruct', 'gpt-4.1-mini', 'gpt-4.1', 'human']:
            print(f'model: {model}, fl: {fl}')
            values = [judge[model][fl][a] for a in aspects[:-1]]
            X = np.vstack(values).T
            X_val, X_test = X[idx[:split]], X[idx[split:]]

            w = np.ones(X_val.shape[1]) / X_val.shape[1]
            bounds = [(0, None)] * X_val.shape[1]
            constraints = {
                'type': 'eq',
                'fun': lambda w: np.sum(w) - 1
            }
            result = minimize(lambda w: np.sum((X_val @ w - y_val) ** 2), w, method='SLSQP', bounds=bounds, constraints=constraints)
            if result.success:
                print("Optimized weights:", result.x)
            else:
                print("Optimization failed:", result.message)
                exit()
            w = np.round(result.x, 2)
            print(w)
            y_pred = X_test @ w
            print('calibrated:', np.corrcoef([y_test, y_pred])[0][1])
            w = [0.25, 0.25, 0.25, 0.25]
            y_pred = X_test @ w
            print('original:', np.corrcoef([y_test, y_pred])[0][1])
