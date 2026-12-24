# Academic_IPC_Prediction_and_Analytics_System
Project Link: https://academicipcpredictionandanalyticssy.vercel.app/
AI-powered legal text classification system that predicts IPC sections from complaint descriptions using NLP, TF-IDF and Machine Learning.
------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# IPC Prediction and Analytics System

An AI-powered web application that analyzes user-submitted complaints and predicts relevant Indian Penal Code (IPC) sections using Natural Language Processing (NLP) and Machine Learning.

The system combines a Flask backend, a Linear Support Vector Machine (SVM) classifier, TF-IDF feature extraction and a web-based interface to provide IPC predictions, history and analytics.

## Features

- **IPC Prediction:** Classifies complaint descriptions into relevant IPC categories.
- **NLP Preprocessing:** Cleans and processes complaint text, including handling negation terms.
- **Machine Learning:** Uses TF-IDF vectorization and Linear SVM classification.
- **Prediction History:** Stores and retrieves previous prediction records.
- **Analytics Dashboard:** Presents prediction-related insights.
- **Database Integration:** Uses MySQL for data persistence.
- **Web Interface:** Separate interfaces for prediction, history, analytics and feedback.

## Technology Stack

| Component | Technologies |
|---|---|
| Language | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| Machine Learning | Scikit-learn, Linear SVM |
| NLP | NLTK |
| Feature Extraction | TF-IDF |
| Data Processing | Pandas, NumPy |
| Model Serialization | Joblib / Pickle |
| Database | MySQL |
| Deployment | Render, Vercel |

## Machine Learning Workflow

1. **Data Preparation:** Collection, cleaning and preparation of IPC-related complaint data.
2. **Text Preprocessing:** Text cleaning, tokenization, lemmatization and negation handling.
3. **Feature Extraction:** TF-IDF converts complaint descriptions into numerical feature vectors.
4. **Model Training:** Multiple classification algorithms are evaluated.
5. **Model Selection:** Linear SVM is selected based on the highest reported accuracy.
6. **Prediction:** The trained model processes complaint descriptions and predicts relevant IPC categories.

## Model Evaluation

Five machine learning algorithms were evaluated:

| Model | Accuracy |
|---|---:|
| Linear SVM | **84.29%** |
| Logistic Regression | 79.32% |
| Multinomial Naive Bayes | 76.70% |
| Random Forest | 73.56% |
| XGBoost | 67.80% |

**Selected Model:** Linear Support Vector Machine (SVM)

- Reported accuracy: **84.29%**
- Classification categories: **46 IPC classes**
- Training samples: **1,527**
- Testing samples: **382**

*Results are based on the model evaluation outputs from the development notebooks.*

## Project Structure

```text
IPC_Prediction_and_analytics_System/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── database/
│   ├── ml/
│   │   ├── preprocessing.py
│   │   ├── svm_model.pkl
│   │   └── tfidf_vectorizer.pkl
│   ├── routes/
│   │   └── api.py
│   └── services/
│
├── frontend/
│   ├── index.html
│   ├── analytics.html
│   ├── history.html
│   ├── feedback.html
│   ├── script.js
│   └── style.css
│
├── mlmodel/
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   ├── models/
│   ├── notebooks/
│   ├── outputs/
│   └── src/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd IPC_Prediction_and_analytics_System
```

### 2. Create and activate a virtual environment

```bash
py -m venv env
```

Windows PowerShell:

```powershell
.\env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
py -m pip install -r backend/requirements.txt
```

### 4. Configure the database

- Install and start MySQL.
- Create the required database.
- Configure database credentials and application settings in your local `.env` file.
- Initialize the database as required by the application.

### 5. Run the backend

```bash
cd backend
py app.py
```

Open the frontend in a browser and configure its API endpoint to connect to the running Flask backend.

## Future Enhancements

- Improve classification performance across underrepresented IPC categories.
- Expand and diversify the complaint dataset.
- Enhance prediction explainability.
- Improve handling of complaints involving multiple offences.
- Incorporate updated legal provisions under the Bharatiya Nyaya Sanhita (BNS).

## Disclaimer

This project is developed for educational and research purposes. Its predictions are intended as preliminary legal information support and must not be considered professional legal advice. All predictions require independent verification.

## Contributors

Developed as an academic project focused on applying Machine Learning and Natural Language Processing to legal text classification and crime analytics.
