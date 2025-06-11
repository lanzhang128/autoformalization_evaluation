import os
import json
import argparse

from tqdm import tqdm


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Count Syntactic')
    parser.add_argument('--formal_json', default='datasets/minif2f_valid.json',
                        help='json file that stores formal codes')
    parser.add_argument('--formal_language', default='Isabelle/HOL', help='formal language')
    args = parser.parse_args()

    with open(args.formal_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    if args.formal_language == 'Isabelle/HOL':
        tp = 'isabelle'
    elif args.formal_language == 'Lean4':
        tp = 'lean4'
    else:
        raise ValueError

    count = 0
    pass_count = 0

    for key in tqdm(json_dic.keys()):
        with open(os.path.join(args.formal_json[:-5], f'{tp}_{key}.error.log'), 'r', encoding='utf-8') as f:
            correctness = f.readlines()[0].split()[2]
        count += 1
        assert correctness in ['True', 'False']
        if correctness == 'True':
            pass_count += 1

    print({'Pass Count': pass_count, 'Pass Rate': pass_count / count})