import os
from src.acquire import get_raw_data
from src.profiling import inspect_data, load_data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'clothing_review_raw.csv')

get_raw_data(RAW_DATA_PATH)     
df = load_data(RAW_DATA_PATH)   
inspect_data(df)

# cd data-cleaning-practice/women's_e-commerce_clothing