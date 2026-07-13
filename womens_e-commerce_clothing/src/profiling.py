import os
import pandas as pd
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'clothing_review_raw.csv')


def load_data(file_path):
    """"Function to load data from a CSV file."""
    df = pd.read_csv(file_path)
    return df


def check_dataset_structure(df):
    """Function to check the structure of the dataset."""
    print('Structure of dataset: ')
    df.info()
    print(df.dtypes)
    print(df.shape)
    


def inspect_data(df):
    """Check gaps in data quality"""
    # Nulls
    print(f'\nAmount of Nulls {df.isnull().sum()}')
    # Null-overlap 
    nulls_dn = df['Division Name'].isnull()
    nulls_dpn = df['Department Name'].isnull()
    nulls_cn = df['Class Name'].isnull()
    print(f'\nMissing values are in same rows Division Name and Department Name - {df[nulls_dn].index.equals(df[nulls_dpn].index)}')
    print(f'\nMissing values are in same rows Division Name and Class Name - {df[nulls_dn].index.equals(df[nulls_cn].index)}')

    # check duplicates
    print(f'\nAmount of duplicated rows {df.duplicated().sum()}')

    # inconsistent values in categories
    print(
        f'\ninconsistencies: {df['Division Name'].value_counts(dropna=False)}')
    print(
        f'\ninconsistencies: {df['Department Name'].value_counts(dropna=False)}')
    print(f'\ninconsistencies: {df['Class Name'].value_counts(dropna=False)}')

    # number range checking
    print(f'\nage evaluation {df['Age'].describe()}')
    print(f'\nRating evaluation {df['Rating'].value_counts().sort_index()}')
    print(f'\nRecommended IND evaluation {df['Recommended IND'].value_counts().sort_index()}')

    # whitespace check
    column_names = ['Title', 'Division Name', 'Department Name', 'Class Name']
    for col in column_names:
        count = (
            df[col].notna() &
            (df[col] != df[col].str.strip())).sum()
        print(f"{col}: {count}")


if __name__ == "__main__":
    df = load_data(RAW_DATA_PATH)
    check_dataset_structure(df)
    inspect_data(df)
