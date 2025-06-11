import numpy as np
import pandas as pd

if __name__ == '__main__':
    stats = {}
    aspects = ['LP', 'MC', 'FV', 'FQ', 'OA']
    for fl in ['isabelle', 'lean4']:
        stats[fl] = {}
        for fo in ['gt', 'zs']:
            stats[fl][fo] = {}
            df = pd.read_csv(f'subset_{fl}/anno_{fo}.csv')
            for index, row in df.iterrows():
                d = row['Key'].split('_')[0]
                if d not in stats[fl][fo].keys():
                    stats[fl][fo][d] = {a: [] for a in aspects}
                for a in aspects:
                    stats[fl][fo][d][a].append(row[a])

            for d in stats[fl][fo].keys():
                print(f'{fl} {fo} {d}')
                for a in aspects:
                    values = stats[fl][fo][d][a]
                    print(f'{a}: mean {np.mean(values)} std {np.std(values)}')
