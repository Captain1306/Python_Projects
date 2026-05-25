import pandas as pd
import numpy as np
import ast

data=pd.read_csv('D:\\Programming\\datasets\\emails.csv')
file= open("Vocabulary.txt","r")
content = file.read()
vocabulary = ast.literal_eval(content)
x = np.zeros((data.shape[0], len(vocabulary)))
y = np.zeros((data.shape[0]))

for i in range(data.shape[0]):
    email = data.iloc[i,0].split()

    for email_word in email:
        if email_word.lower() in vocabulary:
            x[i,vocabulary[email_word]] +=1
            y[i] = data.iloc[i,1]

np.save(r"D:\Programming\datasets\x.npy", x)
np.save(r"D:\Programming\datasets\y.npy", y)

