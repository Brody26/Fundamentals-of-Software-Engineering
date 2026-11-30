import re

text = 'He jests at scars.    That never felt a wound!Hello, friend!  Are you OK?'

sentences = re.findall(r'[^.!?]+[.!?]', text)
clean_sentences = [s.strip() for s in sentences]

for sentence in clean_sentences:
    print(sentence)

print(f'Предложений в тексте: {len(sentences)}')