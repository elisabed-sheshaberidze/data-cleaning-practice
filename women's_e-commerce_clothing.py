import kagglehub
import os
import pandas as pd
path = kagglehub.dataset_download(
    "nicapotato/womens-ecommerce-clothing-reviews")
files = os.listdir(path)
csv_file = os.path.join(path, files[0])
df = pd.read_csv(csv_file)
# info = df.info()
# print(info)

# problematic Title, Review Text, Division Name, Department Name, Class Name
# uniq_dn = df['Division Name'].unique()
# uniq_dpn = df['Department Name'].unique()
# uniq_cn = df['Class Name'].unique()
# print(uniq_dn)
# # Initmates here
# print(uniq_dpn)
# print(uniq_cn)
# print(df['Rating'].unique())
# print(df['Recommended IND'].unique())
# print(df['Age'].describe())
# print(df['Positive Feedback Count'].describe())
# print(df.duplicated().sum())
# print((df['Title'].str.strip() == '').sum())
# print((df['Review Text'].str.strip() == '').sum())
# print(list(df.shape))
# print(df.head(3))
# print(df.loc[df['Age'] < 19])
