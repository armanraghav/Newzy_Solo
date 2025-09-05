from sklearn.model_selection import GridSearchCV
from sklearn.naive_bayes import MultinomialNB

def tune_hyperparameters(X_train, y_train, cv=5):
    """
    Perform grid search to find the best hyperparameters for MultinomialNB.
    
    Parameters:
    - X_train: training features
    - y_train: training labels
    - cv: number of cross-validation folds
    
    Returns:
    - best_estimator_: the best model found by grid search
    - best_params_: best hyperparameters
    """
    param_grid = {
        'alpha': [0.1, 0.5, 1.0, 5.0, 10.0],  # smoothing parameter
        'fit_prior': [True, False]
    }
    
    grid_search = GridSearchCV(MultinomialNB(), param_grid, cv=cv, n_jobs=-1, verbose=1)
    grid_search.fit(X_train, y_train)
    
    print("Best parameters found:", grid_search.best_params_)
    print("Best cross-validation score:", grid_search.best_score_)
    
    return grid_search.best_estimator_, grid_search.best_params_