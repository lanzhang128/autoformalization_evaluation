import random
import json


if __name__ == '__main__':
    random.seed(20260501)

    samples = {}
    metas = {}
    for d in ['minif2f', 'proofnet']:
        samples[d] = []
        metas[d] = []
        with open(f'../datasets/{d}_valid.json', 'r', encoding='utf-8') as f:
            valid = json.load(f)

        with open(f'../test_results/{d}_valid/gpt-4.1_zs.json', 'r', encoding='utf-8') as f:
            gpt = json.load(f)

        with open(f'../test_results/{d}_valid/Qwen2.5-7B-Instruct_fs.json', 'r', encoding='utf-8') as f:
            qwen = json.load(f)

        sample_keys = random.sample(list(valid.keys()), 50)

        for key in sample_keys:
            sample = {'nl': valid[key]['latex']}
            meta = {}
            candidates = ['human', 'gpt-4.1', 'qwen-2.5']
            random.shuffle(candidates)
            for i in range(len(candidates)):
                if candidates[i] == 'human':
                    fl = valid[key]['lean4']
                elif candidates[i] == 'gpt-4.1':
                    fl = gpt[key]['lean4']
                else:
                    fl = qwen[key]['lean4']

                sample[f'fl_{i + 1}'] = fl
                sample[f'fl_{i + 1}_OA'] = 0
                meta[f'fl_{i + 1}'] = candidates[i]
            sample['rank'] = []
            samples[d].append(sample)
            metas[d].append(meta)

    with open('samples.json', 'w', encoding='utf-8') as f:
        json.dump(samples, f, ensure_ascii=False, indent=4)
    with open('metas.json', 'w', encoding='utf-8') as f:
        json.dump(metas, f, ensure_ascii=False, indent=4)

