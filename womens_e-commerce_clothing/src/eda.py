import os
import pandas as pd
import matplotlib.pyplot as plt
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED_DATA_PATH = os.path.join(
    BASE_DIR, 'data', 'processed', 'clothing_review_processed.csv')
FIGURES_DIR = os.path.join(BASE_DIR, 'reports', 'figures')


def load_data(df):
    """Load cleaned data from dataset""" 
    return pd.read_csv(df)


def age_distribution(df):
    """Plots the distribution of age in the dataset."""
    fig, ax = plt.subplots()
    ax.set_title('Age Distribution')
    ax.set_xlabel('Age')
    ax.set_ylabel('Number of Customers')

    counts, bins, patches = ax.hist(df['Age'], rwidth=0.9)
    offset = max(counts) * 0.03
    for x, count, patch in zip(bins[:-1], counts, patches):
        ax.text(x, count, str(count))

        center = patch.get_x() + patch.get_width() / 2
        ax.vlines(
            center,
            count,
            count + offset,
            colors="black",
            linestyles="--",
            linewidth=1,)

    fig.savefig(os.path.join(FIGURES_DIR, 'age_distribution.png'))
    plt.show()


df = load_data(PROCESSED_DATA_PATH)
age_distribution(df)
