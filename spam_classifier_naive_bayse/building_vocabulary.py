import pandas as pd
import nltk
from nltk.corpus import words

data=pd.read_csv('D:\\Programming\\datasets\\emails.csv')
nltk.download('words')
vocabulary={}
set_words=set(words.words())

def building_vocab(curr_email):
    idx=len(vocabulary)
    for word in curr_email:
        if word.lower() not in vocabulary and word.lower() in set_words:
            vocabulary[word.lower()]=idx
            idx+=1

if __name__ == '__main__':
    for i in range(data.shape[0]):
        curr_email=data.iloc[i,0].split()
        print(f'current email is {i}/{data.shape[0]} and the \
              length of vocabulary is {len(vocabulary)}')
        
        building_vocab(curr_email)

    file = open("Vocabulary.txt","w")
    file.write(str(vocabulary))
    file.close()