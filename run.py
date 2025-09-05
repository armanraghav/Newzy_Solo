import os
import pandas as pd
from sklearn.datasets import load_files
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np

def load_old_csv_dataset(csv_path):
    """
    Load old dataset from CSV file.
    Assumes CSV has columns 'text' and 'category' (adjust if different).
    Returns list of texts and list of labels.
    """
    df = pd.read_csv(csv_path)
    texts = df['text'].astype(str).tolist()
    labels = df['category'].tolist()
    return texts, labels

def main():
    # Paths
    old_csv_path = os.path.join('data', 'BBC News Train.csv')
    new_data_folder = os.path.join('data', '20news-19997', '20_newsgroups')

    print(f"Loading old CSV dataset from {old_csv_path} ...")
    old_texts, old_labels_simple = load_old_csv_dataset(old_csv_path)

    print(f"Loading new dataset from {new_data_folder} ...")
    new_data = load_files(new_data_folder, encoding='utf-8', decode_error='ignore')

    # Mapping 20 Newsgroups categories to simple categories
    mapping_20news_to_simple = {
        'alt.atheism': 'religion',
        'comp.graphics': 'technology',
        'comp.os.ms-windows.misc': 'technology',
        'comp.sys.ibm.pc.hardware': 'technology',
        'comp.sys.mac.hardware': 'technology',
        'comp.windows.x': 'technology',
        'misc.forsale': 'business',
        'rec.autos': 'sports',
        'rec.motorcycles': 'sports',
        'rec.sport.baseball': 'sports',
        'rec.sport.hockey': 'sports',
        'sci.crypt': 'technology',
        'sci.electronics': 'technology',
        'sci.med': 'health',
        'sci.space': 'technology',
        'soc.religion.christian': 'religion',
        'talk.politics.guns': 'politics',
        'talk.politics.mideast': 'politics',
        'talk.politics.misc': 'politics',
        'talk.religion.misc': 'religion',
    }

    # Convert 20 Newsgroups labels to simple categories using the mapping
    new_labels_raw = [new_data.target_names[i] for i in new_data.target]
    new_labels_simple = [mapping_20news_to_simple.get(label, 'other') for label in new_labels_raw]

    # Combine all simple categories from both datasets
    all_labels_simple = sorted(set(old_labels_simple) | set(new_labels_simple))
    unified_label_to_index = {label: idx for idx, label in enumerate(all_labels_simple)}

    # Encode labels to integers using unified mapping
    old_labels_final = [unified_label_to_index[label] for label in old_labels_simple]
    new_labels_final = [unified_label_to_index[label] for label in new_labels_simple]

    # Combine texts and labels
    combined_texts = old_texts + new_data.data
    combined_labels = np.array(old_labels_final + new_labels_final)

    print(f"Total samples combined: {len(combined_texts)}")
    print(f"Number of categories: {len(unified_label_to_index)}")
    print(f"Categories: {all_labels_simple}")

    # Vectorize combined texts
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    X = vectorizer.fit_transform(combined_texts)
    y = combined_labels

    # Train classifier
    clf = LogisticRegression(max_iter=1000)
    print("Training classifier on combined dataset...")
    clf.fit(X, y)
    print("Training completed.")

    # Save model, vectorizer, and target names (list ordered by index)
    joblib.dump(clf, 'model.joblib')
    joblib.dump(vectorizer, 'vectorizer.joblib')
    joblib.dump(all_labels_simple, 'target_names.joblib')
    print("Model, vectorizer, and target names saved.")

if __name__ == "__main__":
    main()