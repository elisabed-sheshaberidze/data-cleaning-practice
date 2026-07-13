import os
import pandas as pd
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'clothing_review_raw.csv')
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'clothing_review_processed.csv')

def drop_unnamed_column(df):
    """Drop leftover index column from CSV export (saved without index=False)"""
    df = df.drop(columns=['Unnamed: 0'])
    return df

def drop_missing_category_rows(df):
    """Drop rows with missing values in 'Division Name', 'Department Name', and 'Class Name' columns.
    Since nulls are on the same rows checking one column is enough"""

    return df.dropna(subset=['Division Name'])

def fix_division_name_typos(df):
    """Fix typos in the 'Division Name' column."""
    df['Division Name'] = df['Division Name'].replace('Initmates', 'Intimates')
    return df

def flag_missing_title(df):
    """Creating flag for ''Title' for cells with null value"""
    df['has_title'] = df['Title'].notna()
    return df


def flag_missing_review_text(df):
    """Creating flag for 'Review Text' for cells with null value'"""
    df['has_review_text'] = df['Review Text'].notna()
    return df

def replace_null_title(df):
    """Replaces null values with empty sting '' """
    df['Title'] = df['Title'].fillna('')
    return df

def replace_null_review_text(df):
    """Replaces null values with empty sting '' """
    df['Review Text'] = df['Review Text'].fillna('')
    return df

def clean_data(df):
    df = drop_unnamed_column(df)
    df = drop_missing_category_rows(df)
    df = fix_division_name_typos(df)
    df = flag_missing_title(df)
    df = flag_missing_review_text(df)
    df = replace_null_title(df)
    df = replace_null_review_text(df)
    return df

if __name__ == '__main__':
    df = pd.read_csv(RAW_DATA_PATH)
    df = clean_data(df)
    df.to_csv(PROCESSED_DATA_PATH, index=False)
