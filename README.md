# 🎬 Sentiment Analysis Web App

An end-to-end NLP web application that predicts whether a movie review is **Positive** or **Negative** using Machine Learning.

## 📊 Model Performance
- **Algorithm:** Logistic Regression with TF-IDF
- **Dataset:** IMDB 50K Movie Reviews
- **Accuracy:** ~88%

## 🛠️ Tech Stack
- **Backend:** Python, Flask, Scikit-learn, TF-IDF
- **Frontend:** React.js, Vite, CSS3
- **ML:** Logistic Regression, NLP Preprocessing

## 📁 Project Structure
```
sentiment-analysis/
├── backend/
│   ├── train_model.py      # Train and save the ML model
│   ├── app.py              # Flask REST API
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── src/
    │   ├── App.jsx          # Main React component
    │   ├── App.css          # Styling
    │   └── main.jsx         # Entry point
    ├── index.html
    └── package.json
```

## 🚀 How to Run

### Step 1 — Train the Model
```bash
cd backend
pip install -r requirements.txt
# Download IMDB Dataset.csv from Kaggle and place it in backend/
python train_model.py
```

### Step 2 — Start Flask API
```bash
cd backend
python app.py
# Runs on http://localhost:5000
```

### Step 3 — Start React Frontend
```bash
cd frontend
npm install
npm run dev
# Runs on http://localhost:5173
```

## 📸 Screenshot
> Enter any movie review → Get instant Positive/Negative prediction with confidence score

## 📄 Dataset
[IMDB Dataset of 50K Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews) — Kaggle
