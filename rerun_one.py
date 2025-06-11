import os
import json

from llm import OpenAILLM
from agent import SoftCritiqueAgent


if __name__ == '__main__':
    file = 'test_results/proofnet_valid/gpt-4.1-mini_gpt-4.1_zs_lean4.json'
    openai_model = 'gpt-4.1-mini'
    formal_language = 'Lean4'
    aspect = 'formula'
    key = '157'

    with open(file, 'r', encoding='utf-8') as f:
        res = json.load(f)

    with open('api_key.txt', 'r', encoding='utf-8') as f:
        api_key = f.read()

    gpt = OpenAILLM(api_key=api_key, model=openai_model)

    with open(os.path.join('aspects', f'{aspect}.txt'), 'r', encoding='utf-8') as f:
        agents_soft = SoftCritiqueAgent(
            llm=gpt, formal_language=formal_language,
            aspect_description=f.read())

    if formal_language == 'Isabelle/HOL':
        tp = 'isabelle'
    elif formal_language == 'Lean4':
        tp = 'lean4'
    else:
        raise ValueError

    aspect_evaluation, _ = agents_soft(
        informal_statement=res[key]['latex'], formalization=res[key][tp])
    res[key][aspect] = aspect_evaluation

    with open(file, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=4)
