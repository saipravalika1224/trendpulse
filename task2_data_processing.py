import pandas as pd
import os
from datetime import datetime


def process_to_csv():
    # 1. Use the correct filename (today's date)
    date_str = datetime.now().strftime('%Y%m%d')
    json_path = f"data/trends_{date_str}.json"
    csv_path = "data/cleaned_trends.csv"

    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found. Run Task 1 first!")
        return

    # 2. Load the new categorized data
    print(f"Reading categorized data from {json_path}...")
    df = pd.read_json(json_path)

    # 3. Data Cleaning & Organization
    # Ensure scores and comments are treated as numbers
    df['score'] = pd.to_numeric(df['score'], errors='coerce').fillna(0)
    df['num_comments'] = pd.to_numeric(df['num_comments'], errors='coerce').fillna(0)

    # Fill any missing authors
    df['author'] = df['author'].fillna('Anonymous')

    # 4. Sort by Category first, then by Score (highest popularity first)
    df = df.sort_values(by=['category', 'score'], ascending=[True, False])

    # 5. Save the final Clean CSV
    df.to_csv(csv_path, index=False)
    print(f"\nTask 2 Complete! Cleaned {len(df)} stories.")
    print(f"File saved to: {csv_path}")


if __name__ == "__main__":
    process_to_csv()