import os
import json
import argparse

from tqdm import tqdm

from agent import HardCritiqueAgent


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Hard Critique')
    parser.add_argument('--formal_json', default='datasets/minif2f_valid.json',
                        help='json file that stores formal codes')
    parser.add_argument('--formal_languages', nargs='+', default=['Isabelle/HOL'], help='formal languages')
    args = parser.parse_args()

    with open(args.formal_json, 'r', encoding='utf-8') as f:
        json_dic = json.load(f)

    if not os.path.exists(args.formal_json[:-5]):
        os.mkdir(args.formal_json[:-5])

    agents_hard = {}
    for formal_language in args.formal_languages:
        agents_hard[formal_language] = HardCritiqueAgent(
            formal_language=formal_language,
            file_dir=args.formal_json[:-5])

    for key in tqdm(json_dic.keys()):
        for formal_language in args.formal_languages:
            if formal_language == 'Isabelle/HOL':
                tp = 'isabelle'
            elif formal_language == 'Lean4':
                tp = 'lean4'
            else:
                raise ValueError

            correctness, error_details = agents_hard[formal_language](
                formalization=json_dic[key][tp],
                file_prefix=f'{tp}_{key}')

    if 'Isabelle/HOL' in agents_hard.keys():
        agents_hard['Isabelle/HOL'].theorem_prover.terminate()
