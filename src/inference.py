from src.save_load import load_model
from src.data_preprocessing import preprocess_text

def predict_category(text, model, vectorizer, label_encoder):
    """
    Preprocess input text, vectorize it, and predict the category.
    """
    cleaned_text = preprocess_text(text)
    features = vectorizer.transform([cleaned_text])
    pred_label = model.predict(features)
    category = label_encoder.inverse_transform(pred_label)
    return category[0]

if __name__ == "__main__":
    import sys
    from sklearn.preprocessing import LabelEncoder
    import pandas as pd

    # Load model and vectorizer
    model, vectorizer = load_model()

    # Load label encoder classes from training data
    df = pd.read_csv('data/BBC News Train.csv')
    le = LabelEncoder()
    le.fit(df['Category'])

    # Get text input from command line argument
    if len(sys.argv) > 1:
        text_input = sys.argv[1]
        prediction = predict_category(text_input, model, vectorizer, le)
        print(f"Predicted category: {prediction}")
    else:
        print("Please provide a text input as a command line argument.")