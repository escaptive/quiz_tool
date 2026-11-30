from difflib import SequenceMatcher

def simplify(string):
    old_chars = list(string)
    new_chars = []

    for char in old_chars:
        if char.isalnum():
            new_chars.append(char.lower())

    return "".join(new_chars)

def answer_check(answer, submission):
    similarity = SequenceMatcher(None, simplify(answer), simplify(submission)).ratio()
    print (similarity)
    if similarity == 1:
        return 'correct'
    elif similarity > 0.8:
        return 'similar'
    else:
        return 'incorrect'


a = 'internet of-things'
b = 'internet of Thungs'

print(answer_check(a, b))
