import json
from scores import cal_em_pm
from sklearn.metrics import cohen_kappa_score, confusion_matrix
from scipy.stats import kendalltau


if __name__ == '__main__':
    if __name__ == '__main__':
        for d in ['minif2f', 'proofnet']:
            with open(f'{d}_annos.json', 'r', encoding='utf-8') as f:
                annos = json.load(f)

            scores = {'em': 0, 'pm': 0}
            count_em = 0
            count_pm = 0
            y1 = []
            y2 = []
            label = {'<': -1, '=': 0, '>': 1}

            for key in annos.keys():
                sources = ['human', 'gpt-4.1', 'qwen-2.5']
                count_em += 1
                count_pm += len(annos[key]['annotator1_pairs'])

                em, pm = cal_em_pm(annos[key]['annotator1_pairs'], annos[key]['annotator2_pairs'])
                scores['em'] += em
                scores['pm'] += pm

                for pair1, pair2 in zip(annos[key]['annotator1_pairs'], annos[key]['annotator2_pairs']):
                    assert pair1[0] == pair2[0]
                    assert pair1[2] == pair2[2]
                    y1.append(label[pair1[1]])
                    y2.append(label[pair2[1]])

            print(d)
            print(confusion_matrix(y_true=y1, y_pred=y2))
            print(f'em: {scores["em"] / count_em * 100:.2f}, '
                  f'pm: {scores["pm"] / count_pm * 100:.2f},'
                  f'kappa: {cohen_kappa_score(y1, y2)}')
