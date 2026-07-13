import os
from src.acquire import get_raw_data
from src.profiling import inspect_data, load_data, check_dataset_structure
from src.cleaning import clean_data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_PATH = os.path.join(
    BASE_DIR, 'data', 'raw', 'clothing_review_raw.csv')
PROCESSED_DATA_PATH = os.path.join(
    BASE_DIR, 'data', 'processed', 'clothing_review_processed.csv')

get_raw_data(RAW_DATA_PATH)

df = load_data(PROCESSED_DATA_PATH)


# df = clean_data(df)
# df.to_csv(PROCESSED_DATA_PATH, index=False)

check_dataset_structure(df)
inspect_data(df)


# cd data-cleaning-practice/womens_e-commerce_clothing
# venv\Scripts\Activate.ps1
