from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize_text(corpus, max_features=5000):
    """
    Convert a list of text documents into TF-IDF feature vectors.
    
    Parameters:
    - corpus: list or pandas Series of text documents
    - max_features: maximum number of features to keep
    
    Returns:
    - X: TF-IDF feature matrix
    - vectorizer: fitted TfidfVectorizer object
    """
    vectorizer = TfidfVectorizer(max_features=max_features)
    X = vectorizer.fit_transform(corpus)
    return X, vectorizer