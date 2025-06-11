import json
import argparse

from tqdm import tqdm

from utils import judge_value

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='count semantic')
    parser.add_argument('--result_json', default='test_results/gpt-4.1-mini_minif2f_valid_isabelle.json',
                        help='json file that stores formal codes')
    args = parser.parse_args()

    with open(args.result_json, 'r', encoding='utf-8') as f:
        res = json.load(f)

    aspects = ['pre_arg_structure', 'quantification', 'formula', 'relation',
               'concept', 'constant', 'operator',
               'syntax_validity', 'referential_completeness', 'type_match',
               'conciseness', 'logical_consistency']

    stat = {'count': 0}
    for aspect in aspects:
        stat[aspect] = {'pass': 0.0, 'valid': '', 'invalid': ''}

    for key in tqdm(res.keys()):
        stat['count'] += 1
        for aspect in aspects:
            judgement = judge_value(res[key][aspect])
            if judgement is None:
                print(aspect)
                print(key)
                print(res[key][aspect])
                exit()
            if judgement == 1:
                stat[aspect]['pass'] += 1
                stat[aspect]['valid'] += f'{key} '
            else:
                stat[aspect]['invalid'] += f'{key} '

    for aspect in aspects:
        pass_rate = stat[aspect]['pass'] / stat['count']
        stat[aspect]['pass'] = pass_rate
        print(f'{aspect}: {pass_rate}')

    syn1_dic = {
        'logical preservation': ['pre_arg_structure', 'quantification', 'formula', 'relation'],
        'mathematical consistency': ['concept', 'constant', 'operator'],
        'formal validity': ['syntax_validity', 'referential_completeness', 'type_match'],
        'formal quality': ['conciseness', 'logical_consistency']
    }

    for key in syn1_dic.keys():
        invalid = []
        for aspect in syn1_dic[key]:
            invalid += stat[aspect]['invalid'].split()
        invalid = list(set(invalid))
        pass_rate = 1 - len(invalid) / stat['count']
        stat[key] = {'pass': pass_rate, 'invalid': ' '.join(invalid)}
        print(f'{key}: {pass_rate}')

    syn2_dic = {
        'alignment faithfulness': ['logical preservation', 'mathematical consistency'],
        'formalization correctness': ['formal validity', 'formal quality']
    }

    for key in syn2_dic.keys():
        invalid = []
        for aspect in syn2_dic[key]:
            invalid += stat[aspect]['invalid'].split()
        invalid = list(set(invalid))
        pass_rate = 1 - len(invalid) / stat['count']
        stat[key] = {'pass': pass_rate, 'invalid': ' '.join(invalid)}
        print(f'{key}: {pass_rate}')

    invalid = []
    for aspect in syn2_dic.keys():
        invalid += stat[aspect]['invalid'].split()
    invalid = list(set(invalid))
    pass_rate = 1 - len(invalid) / stat['count']
    stat['overall'] = {'pass': pass_rate, 'invalid': ' '.join(invalid)}
    print(f'overall: {pass_rate}')

    with open(args.result_json[:-4] + 'stat.json', 'w', encoding='utf-8') as f:
        json.dump(stat, f, ensure_ascii=False, indent=4)
