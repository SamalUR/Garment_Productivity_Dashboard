import pandas as pd
import numpy as np


df=pd.read_csv('garments_worker_productivity.csv')
print(df.head())
print("shape of the dataset:", df.shape)
df.info()
print("\nMissing Values per column:")
print(df.isnull().sum())

#data preprocessing
df['team'] = df['team'].astype(str)

df['no_of_workers'] = df['no_of_workers'].round().astype(int)

print(df['department'].value_counts())
df['department'] = df['department'].str.strip().str.lower()

df['wip'] = df['wip'].fillna(0)

df.to_csv('cleaned_garment_productivity.csv', index=False)
print("Cleaned dataset saved successfully as 'cleaned_garment_productivity.csv'!")