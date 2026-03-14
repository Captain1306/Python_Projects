import string

with open("text_for_counter.txt", "r") as file:
    text = file.read()

text = text.lower()
text = text.translate(str.maketrans('', '', string.punctuation))

text=text.split()
word_dict = {}

for word in text:
    if word in word_dict:
        word_dict[word] += 1
    else:
        word_dict[word] = 1

print(word_dict)
