import os
import pandas as pd
import numpy as np
from math import floor, ceil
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
    min_age = df['Age'].min()
    max_age = df['Age'].max()
    min_boundary = floor(min_age/10) * 10
    max_boundary = ceil(max_age/10) * 10
    age_bins = np.arange(min_boundary, max_boundary + 10, 10)

    counts, bins,  patches = ax.hist(df['Age'], bins=age_bins,  rwidth=0.95)
    ax.set_xticks(age_bins)
    offset = max(counts) * 0.03

    for count, patch in zip(counts, patches):
        count = int(count)
        center = patch.get_x() + patch.get_width() / 2
        ax.vlines(center, count, count + offset,
                  colors="black", linestyles="--", linewidth=1)
        ax.text(center, count + offset * 1.2, str(count),
                ha="center", va="bottom")

    fig.savefig(os.path.join(FIGURES_DIR, 'age_distribution.png'))
    plt.show()


def rate_distribution(df):
    """Shows overall distribution of rating. This tells us satisfaction of customers"""
    fig, ax = plt.subplots()
    ax.set_title('Rating Distribution')
    ax.set_xlabel('Ratings')
    ax.set_ylabel('Number of Customers')

    rating_count = df['Rating'].value_counts().sort_index()
    bars = ax.bar(rating_count.index, rating_count.values)
    ax.bar_label(bars)
    fig.savefig(os.path.join(FIGURES_DIR, 'rating_distribution.png'))
    plt.show()


def recommended_distribution(df):
    """Show percentage of customers who recommend and who do not"""
    fig, ax = plt.subplots()
    ax.set_title('Recommendation Distribution')

    value_counts = df['Recommended IND'].value_counts()
    swap_with = {0: 'Not Recommended', 1: 'Recommended'}
    labels = value_counts.index.map(swap_with)

    ax.pie(value_counts.values, labels=labels, autopct='%1.1f%%')
    fig.savefig(os.path.join(FIGURES_DIR, 'recommended_distribution.png'))
    plt.show()


def review_text_distribution(df):
    """Displays the percentage of customer who wrote review text and who do not"""
    fig, ax = plt.subplots()
    ax.set_title('Has Review Text')

    value_counts = df['has_review_text'].value_counts()
    swap_with = {False: 'No Review Text', True: 'Has Review Text'}
    labels = value_counts.index.map(swap_with)
    ax.pie(value_counts.values, labels=labels, autopct='%1.1f%%')
    fig.savefig(os.path.join(FIGURES_DIR, 'review_text_distribution.png'))
    plt.show()


def positive_feedback_distribution(df):
    """Displays positive feedback distribution"""
    fig, ax = plt.subplots()
    ax.set_title('Positive feedback ditribution')
    ax.set_xlabel('Feedback Numeric Range')
    ax.set_ylabel('Number of Feedback')

    min_feedback = df['Positive Feedback Count'].min()
    max_feedback = df['Positive Feedback Count'].max()
    min_boundary = floor(min_feedback/10) * 10
    max_boundary = ceil(max_feedback/10) * 10
    feedback_bins = np.arange(min_boundary, max_boundary + 10, 10)

    counts, bins,  patches = ax.hist(
        df['Positive Feedback Count'], bins=feedback_bins,  rwidth=0.95)
    ax.set_xticks(feedback_bins)
    offset = max(counts) * 0.03

    for count, patch in zip(counts, patches):
        count = int(count)
        center = patch.get_x() + patch.get_width() / 2
        ax.vlines(center, count, count + offset,
                  colors="black", linestyles="--", linewidth=1)
        ax.text(center, count + offset * 1.2, str(count),
                ha="center", va="bottom")

    fig.savefig(os.path.join(
        FIGURES_DIR, 'positive_feedback_distribution.png'))
    plt.show()


def department_review_text_count(df):
    """Shows how many reviews exist per department"""
    fig, ax = plt.subplots()
    ax.set_title('Department Name Review Text Count')
    ax.set_xlabel('Departments')
    ax.set_ylabel('Number of Rating')
    df_with_text = df[df['has_review_text']]
    value_count = df_with_text['Department Name'].value_counts()
    bars = ax.bar(value_count.index, value_count.values)
    ax.bar_label(bars)

    fig.savefig(os.path.join(FIGURES_DIR, 'review_count_per_department.png'))
    plt.show()


def class_review_text_count(df):
    """Shows how many reviews exist per class"""
    fig, ax = plt.subplots()
    ax.set_title('Class Name Review Text Count')
    ax.set_xlabel('Number of Rating')
    ax.set_ylabel('Classes')
    df_with_text = df[df['has_review_text']]
    value_count = df_with_text['Class Name'].value_counts()
    bars = ax.barh(value_count.index, value_count.values)
    ax.bar_label(bars)

    fig.savefig(os.path.join(FIGURES_DIR, 'review_count_per_class.png'))
    plt.show()


def missing_review_text_and_not_reccomendation(df):
    """Shows correlation between the absence of review text and non-recommendation"""
    table = pd.crosstab(df['has_review_text'],
                        df['Recommended IND'], normalize='index') * 100
    table = table.rename(
        index={True: 'Has Review Text', False: 'No Review Text'})
    ax = table.plot(kind='barh', stacked=True)
    for percentage in ax.containers:
        ax.bar_label(percentage, fmt='%.1f%%', label_type='center')
    plt.ylabel('Has Review Text')
    plt.xlabel('Percentage')
    plt.title('Recommendation Rate by Presence of Review Text')
    plt.legend(title='Recommended', labels=['Not Recommended', 'Recommended'])
    plt.savefig(os.path.join(
        FIGURES_DIR, 'missing_review_text_and_not_reccomendation.png'))
    plt.show()


def review_text_length_and_recommendation(df):
    """Shows correlation between the length of the review text determine the outcome (recommend vs. not recommend)"""
    df = df.copy()
    df['review_text_count'] = df['Review Text'].str.len()
    df['length_category'] = pd.cut(df['review_text_count'],
                                   bins=[-1, 190, 450, float('inf')],
                                   labels=['short', 'medium', 'long'])
    table = pd.crosstab(df['length_category'],
                        df['Recommended IND'], normalize='index') * 100
    table = table.rename(columns={0: 'Not Recommended', 1: 'Recommended'})
    ax = table.plot(kind='barh', stacked=True)
    print(table)
    for percentage in ax.containers:
        ax.bar_label(percentage, fmt='%.1f%%', label_type='center')
    plt.xlabel('Percentage')
    plt.ylabel('Review Text Length')
    plt.title('Recommendation Rate by length of Review Text')
    plt.savefig(os.path.join(
        FIGURES_DIR, 'review_text_length_and_recommendation.png'))
    plt.show()


if __name__ == "__main__":
    df = load_data(PROCESSED_DATA_PATH)
    # age_distribution(df)
    # rate_distribution(df)
    # recommended_distribution(df)
    # review_text_distribution(df)
    # positive_feedback_distribution(df)
    # department_review_text_count(df)
    # class_review_text_count(df)
    # missing_review_text_and_not_reccomendation(df)
    # review_text_length_and_recommendation(df)
