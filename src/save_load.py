import joblib

def save_model(model, vectorizer, model_path='models/model.pkl', vectorizer_path='models/vectorizer.pkl'):
    """
    Save the trained model and vectorizer to disk.
    """
    joblib.dump(model, model_path)
    joblib.dump(vectorizer, vectorizer_path)
    print(f"Model saved to {model_path}")
    print(f"Vectorizer saved to {vectorizer_path}")

def load_model(model_path='models/model.pkl', vectorizer_path='models/vectorizer.pkl'):
    """
    Load the trained model and vectorizer from disk.
    """
    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
    print(f"Model loaded from {model_path}")
    print(f"Vectorizer loaded from {vectorizer_path}")
    return model, vectorizer