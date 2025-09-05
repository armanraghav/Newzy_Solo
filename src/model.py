from sklearn.naive_bayes import MultinomialNB

def train_and_evaluate(X_train, y_train, X_test, y_test):
    """
    Train a Multinomial Naive Bayes model on the training data and evaluate on the test data.

    Parameters:
    - X_train: Training features
    - y_train: Training labels
    - X_test: Test features
    - y_test: Test labels

    Returns:
    - model: Trained MultinomialNB model
    - y_pred: Predictions on the test set
    """
    model = MultinomialNB()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    return model, y_pred