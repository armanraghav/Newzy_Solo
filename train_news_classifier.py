import os
from sklearn.datasets import load_files
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

def main():
    # Path to your local 20 Newsgroups dataset folder
    data_folder = os.path.join('data/20news-19997/20_newsgroups')  # Adjust if needed

    print(f"Loading dataset from {data_folder} ...")
    dataset = load_files(data_folder, shuffle=True, encoding='utf-8', decode_error='ignore')

    print(f"Number of samples: {len(dataset.data)}")
    print(f"Categories: {dataset.target_names}")

    # Convert text to TF-IDF features
    print("Vectorizing text data with TF-IDF ...")
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    X = vectorizer.fit_transform(dataset.data)
    y = dataset.target

    # Split into train and test sets
    print("Splitting data into train and test sets ...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Logistic Regression classifier
    print("Training Logistic Regression classifier ...")
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_train, y_train)

    # Evaluate on test set
    print("Evaluating model ...")
    y_pred = clf.predict(X_test)
    report = classification_report(y_test, y_pred, target_names=dataset.target_names)
    print(report)

    # Save the trained model and vectorizer
    model_path = 'model.joblib'
    vectorizer_path = 'vectorizer.joblib'
    print(f"Saving model to {model_path} ...")
    joblib.dump(clf, model_path)
    print(f"Saving vectorizer to {vectorizer_path} ...")
    joblib.dump(vectorizer, vectorizer_path)

    # Save the target names for use in prediction
    target_names_path = 'target_names.joblib'
    joblib.dump(dataset.target_names, target_names_path)
    print(f"Saved target names to {target_names_path}")

    print("Training complete!")

if __name__ == "__main__":
    main()