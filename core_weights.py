import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.metrics import root_mean_squared_error


if __name__ == '__main__':
    aspects = ['LP', 'MC', 'FV', 'FQ', 'OA']
    values = {a: [] for a in aspects}
    for fl in ['isabelle', 'lean4']:
        for fo in ['gt', 'zs']:
            df = pd.read_csv(f'subset_{fl}/anno_{fo}.csv')
            for a in aspects:
                values[a].append(df[a].array)
    for a in aspects:
        values[a] = np.hstack(values[a])
    X = [values[a] for a in aspects[:-1]]
    X = np.vstack(X).T
    y = (values['OA'] - 1) / 4
    w = np.ones(X.shape[1]) / X.shape[1]
    bounds = [(0, None)] * X.shape[1]
    constraints = {
        'type': 'eq',
        'fun': lambda w: np.sum(w) - 1
    }
    result = minimize(lambda w: np.sum((X @ w - y) ** 2), w, method='SLSQP', bounds=bounds, constraints=constraints)
    if result.success:
        print("Optimized weights:", result.x)
    else:
        print("Optimization failed:", result.message)
        exit()
    w = np.round(result.x, 2)
    print(w)
    y_pred = X @ w
    print(root_mean_squared_error(y, y_pred) / np.mean(y))
    print(np.corrcoef([y, y_pred])[0][1])
