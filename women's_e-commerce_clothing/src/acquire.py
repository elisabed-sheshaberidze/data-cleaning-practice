import os
import kagglehub
import shutil

def get_raw_data(destination):
    """Get data from Kaggle and save row in data/row folder"""
    path = kagglehub.dataset_download("nicapotato/womens-ecommerce-clothing-reviews")
    files = os.listdir(path)
    og_file = os.path.join(path, files[0])
    shutil.copy(og_file, destination)

if __name__ == '__main__':
    get_raw_data('data/raw/clothing_review_raw.csv')