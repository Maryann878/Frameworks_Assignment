# src/cleaning.py
import pandas as pd

def load_raw(path='data/metadata.csv', nrows=None):
    return pd.read_csv(path, nrows=nrows, low_memory=False)

def clean_basic(df):
    # normalize column names
    df.columns = [c.strip() for c in df.columns]

    # determine publish_time column
    if 'publish_time' not in df.columns:
        for alt in ['publish_date', 'pub_date', 'date']:
            if alt in df.columns:
                df['publish_time'] = df[alt]
                break

    # parse dates safely
    df['publish_time'] = pd.to_datetime(df.get('publish_time'), errors='coerce')

    # extract year
    df['year'] = df['publish_time'].dt.year

    # fill missing title/abstract and compute counts
    df['title'] = df.get('title', pd.Series(dtype=str)).fillna('').astype(str)
    df['abstract'] = df.get('abstract', pd.Series(dtype=str)).fillna('').astype(str)
    df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

    # mark source and journal
    if 'source_x' not in df.columns and 'source' in df.columns:
        df['source_x'] = df['source']
    df['journal'] = df.get('journal', pd.Series(dtype=str)).fillna('Unknown')

    # drop rows with no title and no abstract
    df = df[(df['title'] != '') | (df['abstract'] != '')].copy()

    # drop exact duplicates (title + publish_time)
    df = df.drop_duplicates(subset=['title','publish_time'])

    return df

if __name__ == '__main__':
    print("Loading raw data...")
    df = load_raw('data/metadata.csv')
    print("Raw shape:", df.shape)

    print("Cleaning...")
    df_clean = clean_basic(df)
    print("Clean shape:", df_clean.shape)

    out = 'data/clean_metadata.csv'
    df_clean.to_csv(out, index=False)
    print("Saved cleaned data to", out)
