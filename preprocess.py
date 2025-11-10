
import os
import pandas as pd
from datetime import datetime

def preprocess_csv_files():
    """
    Preprocesses all CSV files in the 'data/raw/' directory and saves them
    to the 'data/processed/' directory.
    """
    input_dir = os.path.join('data', 'raw')
    output_dir = os.path.join('data', 'processed')

    # Create the output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(input_dir):
        if filename.endswith('.csv'):
            input_path = os.path.join(input_dir, filename)
            output_filename = f"preprocessed_{filename}"
            output_path = os.path.join(output_dir, output_filename)

            try:
                # Load the CSV file
                df = pd.read_csv(input_path, encoding='cp949') # Use cp949 encoding for Korean characters

                # Fill missing values with 0
                df.fillna(0, inplace=True)

                # Strip whitespace from string columns
                for col in df.select_dtypes(include=['object']).columns:
                    df[col] = df[col].str.strip()

                # Add 'processed_at' column
                df['processed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                # Save the processed DataFrame
                df.to_csv(output_path, index=False, encoding='utf-8-sig')
                print(f"Successfully preprocessed '{filename}' and saved to '{output_path}'")

            except Exception as e:
                print(f"Error processing file '{filename}': {e}")

if __name__ == "__main__":
    preprocess_csv_files()
