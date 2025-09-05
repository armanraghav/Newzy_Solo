# NEWZY - News Classification System

## Overview

NEWZY is an automated news classification system designed to categorize news articles into six predefined categories: sports, business, politics, technology, health, and religion. The system leverages traditional machine learning techniques, including TF-IDF vectorization and Logistic Regression, to provide accurate and efficient news categorization. It features a FastAPI backend serving the classification model and a React frontend for user interaction, enabling real-time news classification through a user-friendly interface.

## Features

- Supports classification of news articles into six categories.  
- Combines multiple datasets for robust training data.  
- Text preprocessing including tokenization, stopword removal, and TF-IDF feature extraction.  
- Logistic Regression model with hyperparameter tuning for improved accuracy.  
- RESTful API built with FastAPI for serving predictions.  
- React-based frontend for easy user input and result display.  
- Designed for extensibility to support multi-label classification in future versions.

## Project Structure
```
NEWZY/
├── backend/
│   ├── app.py                 # FastAPI application and API endpoints
│   ├── model.joblib           # Serialized trained model
│   ├── vectorizer.joblib      # Serialized TF-IDF vectorizer
│   └── requirements.txt       # Backend dependencies
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── App.js             # Main React app
│   │   └── index.js           # React entry point
│   └── package.json           # Frontend dependencies
├── data/
│   ├── news_dataset.csv       # Original news dataset
│   └── 20newsgroups/          # 20 Newsgroups dataset files
├── notebooks/
│   └── exploratory_analysis.ipynb  # Data analysis and model experiments
├── README.md                  # Project documentation
└── LICENSE                   # License file
```

## Installation

### Backend

1. Navigate to the backend directory:

   ```
   cd backend
   ```
Create and activate a virtual environment (optional but recommended):
```
python -m venv venv
```
```
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
Install dependencies:
```
pip install -r requirements.txt
```
Run the FastAPI server:
```
uvicorn app:app --reload
```
Frontend

Navigate to the frontend directory:
```
cd frontend
```
Install dependencies:
```
npm install
```
Start the React development server:
```
npm start
```

The frontend will be available at 'http://localhost:3000' and will communicate with the backend API.

## Usage

- Open the frontend in your browser.
- Enter or paste a news article text into the input field.
- Submit the text to receive the predicted news category.
- The backend processes the input, applies preprocessing and classification, and returns the result.
- The frontend displays the predicted category to the user.
## Model Training
- The model is trained using a combination of datasets, including a CSV news dataset and the 20 Newsgroups dataset mapped to the target categories. Text preprocessing involves tokenization, stopword removal, and TF-IDF vectorization. Logistic Regression is used as the classifier, with hyperparameter tuning performed via grid search and cross-validation.

- Serialized model and vectorizer files (model.joblib and vectorizer.joblib) are saved and loaded by the backend for prediction.

## Future Work
- Implement multi-label classification to allow articles to belong to multiple categories.
- Integrate advanced NLP models such as transformer-based architectures for improved accuracy.
- Enhance the frontend with additional features like category confidence scores and batch processing.
- Expand dataset coverage and support for multiple languages.
## Contributing
Contributions are welcome. Please fork the repository and submit pull requests for any improvements or bug fixes. For major changes, please open an issue first to discuss your ideas.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
