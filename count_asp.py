import json
import argparse

from tqdm import tqdm

from correlation import judge_value

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='count semantic')
    parser.add_argument('--result_json', default='test_results/gpt-4.1-mini_minif2f_valid_isabelle.json',
                        help='json file that stores formal codes')
    parser.add_argument('--aspect', default='overall', help='aspect of interest')
    args = parser.parse_args()

    with open(args.result_json, 'r', encoding='utf-8') as f:
        res = json.load(f)

    count = 0
    pass_count = 0
    invalid = []
    aspect = args.aspect
    for key in tqdm(res.keys()):
        count += 1
        judgement = judge_value(res[key][aspect])
        if judgement is None:
            print(aspect)
            print(key)
            print(res[key][aspect])
            exit()
        if judgement == 1:
            pass_count += 1
        else:
            invalid.append(key)

    pass_rate = pass_count / count
    print(invalid)
    print(f'{aspect}: {pass_rate}')
