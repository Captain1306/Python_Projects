import pandas as pd
df=pd.read_csv("C:/Users/DELL/.cache/kagglehub/datasets/vivek468/superstore-dataset-final/versions/1/Sample - Superstore.csv",encoding="latin-1")
df.drop_duplicates()
# pd.set_option('display.head_column', None)
print(df)