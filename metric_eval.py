import os
import json
import argparse
import numpy as np
from correlation import judge_value
from tqdm import tqdm

from nltk.translate.bleu_score import corpus_bleu
from nltk.translate.chrf_score import corpus_chrf
from nltk.metrics.distance import edit_distance


def bleu(ref_texts, can_texts):
    bleu_references = [[ref.split()] for ref in ref_texts]
    bleu_candidates = [can.split() for can in can_texts]
    return corpus_bleu(bleu_references, bleu_candidates, weights=(0.25, 0.25, 0.25, 0.25))


def chrf(ref_texts, can_texts):
    chrf_references = [ref.split() for ref in ref_texts]
    chrf_candidates = [can.split() for can in can_texts]
    return corpus_chrf(chrf_references, chrf_candidates)


def ruby(ref_texts, can_texts):
    scores = []
    for ref, can in zip(ref_texts, can_texts):
        sed_score = edit_distance(ref, can)
        scores.append(1 - sed_score / max(len(ref), len(can)))
    return np.mean(scores)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='metrics')
    parser.add_argument('--formal_json', default='test_results/minif2f_test/gpt-4.1_zs.json',
                        help='json file that stores formal codes')
    parser.add_argument('--formal_language', default='Isabelle/HOL', help='formal language')
    parser.add_argument('--judge', default='gpt-4.1-mini', help='judge name')
    args = parser.parse_args()

    if args.formal_language == 'Isabelle/HOL':
        fl = 'isabelle'
    elif args.formal_language == 'Lean4':
        fl = 'lean4'
    else:
        raise ValueError

    if 'minif2f_valid' in args.formal_json:
        temp = 'minif2f_valid'
    elif 'minif2f_test' in args.formal_json:
        temp = 'minif2f_test'
    elif 'proofnet_valid' in args.formal_json:
        temp = 'proofnet_valid'
    elif 'proofnet_test' in args.formal_json:
        temp = 'proofnet_test'
    else:
        raise ValueError

    result_json = os.path.join('test_results', temp,
                               f'{args.judge}_{os.path.basename(args.formal_json)[:-5]}_{fl}.json')

    with open(result_json, 'r', encoding='utf-8') as f:
        res = json.load(f)

    with open(f'datasets/{temp}.json', 'r', encoding='utf-8') as f:
        gt = json.load(f)

    aspects = ['LP', 'MC', 'FV', 'FQ']
    match_dic = {
        'LP': ['pre_arg_structure', 'quantification', 'formula', 'relation'],
        'MC': ['concept', 'constant', 'operator'],
        'FV': ['syntax_validity', 'referential_completeness', 'type_match'],
        'FQ': ['conciseness', 'logical_consistency']
    }
    metrics = {a: [] for a in aspects}
    metrics['OA'] = []
    references = []
    candidates = []

    for key in tqdm(res.keys()):
        references.append(gt[key][fl])
        candidates.append(res[key][fl])

        for a in aspects:
            if a != 'FV':
                score = 0
                for _ in match_dic[a]:
                    judgement = judge_value(res[key][_])
                    score += judgement / len(match_dic[a])
                metrics[a].append(score)
            else:
                with open(os.path.join(args.formal_json[:-5], f'{fl}_{key}.error.log'), 'r', encoding='utf-8') as f:
                    correctness = f.readlines()[0].split()[2]
                assert correctness in ['True', 'False']
                if correctness == 'True':
                    metrics[a].append(1)
                else:
                    metrics[a].append(0)

    w = np.array([0.25, 0.25, 0.25, 0.25])
    X = []
    for a in aspects:
        X.append(metrics[a])
    metrics['OA'] = np.vstack(X).T @ w

    for key in metrics.keys():
        metrics[key] = np.mean(metrics[key])

    metrics['BLEU'] = bleu(references, candidates)
    metrics['ChrF'] = chrf(references, candidates)
    metrics['RUBY'] = ruby(references, candidates)
    temp = ''
    for a in ['BLEU', 'ChrF', 'RUBY'] + aspects + ['OA']:
        temp += f'& {metrics[a]:.3f} '
    print(temp)
