import json
import re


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


def parse_scores(judgments, fv_score, setup):
    if setup == 'OA-TP':
        score = re.findall('Assessment: [1-5]', judgments['OA-TP'], flags=re.DOTALL)
        if score:
            score = int(score[-1].split()[-1])
        else:
            score = re.findall(r'\$\\boxed\{[1-5]\}\$', judgments['OA-TP'], flags=re.DOTALL)
            if score:
                score = int(score[-1].split('{')[-1][0])
            else:
                score = 1
        return score
    else:
        if setup == 'DAA':
            match_dic = {
                'LP': ['logical_preservation'],
                'MC': ['mathematical_consistency'],
                'FQ': ['formal_quality']
            }
        else:
            match_dic = {
                'LP': ['pre_arg_structure', 'quantification', 'formula', 'relation'],
                'MC': ['concept', 'constant', 'operator'],
                'FQ': ['conciseness', 'logical_consistency']
            }
        score = fv_score
        for asp in ['LP', 'MC', 'FQ']:
            temp = 0
            for a in match_dic[asp]:
                temp += judge_value(judgments[a])
            score += temp / len(match_dic[asp])
        score = score / 4
    return score


def cal_em_pm(pairs1, pairs2):
    em = True
    pm = 0
    for pair1, pair2 in zip(pairs1, pairs2):
        if pair1 != pair2:
            em = False
        else:
            pm += 1
    return 1 if em else 0, pm


if __name__ == '__main__':
    for d in ['minif2f', 'proofnet']:
        with open(f'{d}_annos.json', 'r', encoding='utf-8') as f:
            annos = json.load(f)
        with open(f'{d}_annos_eval.json', 'r', encoding='utf-8') as f:
            evals = json.load(f)

        for model in ['deepseek-ai/deepseek-math-7b-instruct',
                      'Qwen/Qwen2.5-Coder-7B-Instruct',
                      'gpt-4.1-mini', 'gpt-4.1', 'gpt-5.4']:
            setups = ['OA-TP', 'DAA', 'OAP']
            scores = {setup: {'em1': 0, 'em2': 0, 'pm1': 0, 'pm2': 0} for setup in setups}
            count_em = 0
            count_pm = 0

            for key in annos.keys():
                sources = ['human', 'gpt-4.1', 'qwen-2.5']
                count_em += 1
                count_pm += len(annos[key]['annotator1_pairs'])
                for setup in setups:
                    temp_pairs = []
                    for i in range(len(sources) - 1):
                        for j in range(i + 1, len(sources)):
                            score_i = parse_scores(evals[key][sources[i]][model], annos[key][sources[i]]['FV']['score'], setup)
                            score_j = parse_scores(evals[key][sources[j]][model], annos[key][sources[j]]['FV']['score'], setup)
                            if score_i < score_j:
                                op = '<'
                            elif score_i > score_j:
                                op = '>'
                            else:
                                op = '='
                            temp_pairs.append([sources[i], op, sources[j]])

                    em1, pm1 = cal_em_pm(temp_pairs, annos[key]['annotator1_pairs'])
                    em2, pm2 = cal_em_pm(temp_pairs, annos[key]['annotator2_pairs'])
                    scores[setup]['em1'] += em1
                    scores[setup]['em2'] += em2
                    scores[setup]['pm1'] += pm1
                    scores[setup]['pm2'] += pm2

            print(f'{d} {model}')
            for setup in setups:
                print(f'em1: {scores[setup]["em1"] / count_em * 100:.2f}, '
                      f'em2: {scores[setup]["em2"] / count_em * 100:.2f}, '
                      f'pm1: {scores[setup]["pm1"] / count_pm * 100:.2f}, '
                      f'pm2: {scores[setup]["pm2"] / count_pm * 100:.2f}')