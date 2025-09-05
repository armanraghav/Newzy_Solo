import pandas as pd
import nltk

def load_data(filepath):
    """
    Load dataset from a CSV file.
    """
    df = pd.read_csv(filepath)
    return df

def download_nltk_resources():
    """
    Download necessary NLTK data files.
    """
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')