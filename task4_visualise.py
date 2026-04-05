import pandas as pd
import matplotlib.pyplot as plt

def create_visualizations():
    # 1. Load the data
    df = pd.read_csv("data/cleaned_trends.csv")

    # Create a figure with two side-by-side charts
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # CHART 1: Number of Stories per Category
    category_counts = df['category'].value_counts()
    category_counts.plot(kind='bar', ax=ax1, color='teal')
    ax1.set_title('Stories Collected per Category')
    ax1.set_ylabel('Count')

    # CHART 2: Total Comments per Category
    comment_stats = df.groupby('category')['num_comments'].sum().sort_values(ascending=False)
    comment_stats.plot(kind='pie', ax=ax2, autopct='%1.1f%%', startangle=140, cmap='Pastel1')
    ax2.set_title('Comment Engagement % by Category')
    ax2.set_ylabel('')  # Remove label for cleaner look

    plt.tight_layout()
    print("Opening visualization window...")
    plt.show()

if __name__ == "__main__":
    create_visualizations()