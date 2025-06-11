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
        return None
