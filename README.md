# 🛍️ AI Product Recommendation System

A full-stack AI-powered product recommendation system that uses 
sentence embeddings and collaborative filtering to suggest 
relevant products with a visual ranking system.

---

## 🚀 Live Demo
> Run locally following the steps below

---

## 🧠 How the AI Works

### 1. Sentence Embeddings (Content-Based Filtering)
- Converts product descriptions into numerical vectors using `sentence-transformers`
- Uses **Cosine Similarity** to find products with similar descriptions
- Example: "Running Shoes" → recommends "Running Shorts", "Jump Rope"

### 2. Collaborative Filtering
- Builds a **User-Product matrix** from user ratings
- Finds products that similar users also liked
- Uses `scikit-learn` cosine similarity on the matrix

### 3. Hybrid Ranking Logic
- Combines both scores into one final score
- Formula: `Final Score = (60% × Similarity) + (40% × Collaborative)`
- Results sorted by final score → best recommendations shown first

---

## 🛠️ Tech Stack

| Part | Technology |
|------|-----------|
| AI / ML | sentence-transformers, scikit-learn |
| Backend | Python, Flask |
| Frontend | React, Axios |
| Data | Pandas, NumPy |

---

## 📁 Project Structure
ai-product-recommender/
├── backend/
│   ├── app.py              ← Flask REST API
│   ├── embeddings.py       ← Sentence embeddings + cosine similarity
│   ├── collaborative.py    ← Collaborative filtering logic
│   ├── ranker.py           ← Hybrid ranking algorithm
│   └── data/
│       ├── products.csv
│       └── user_interactions.csv
├── frontend/
│   └── src/
│       ├── App.js          ← Main React component
│       └── App.css         ← Styling
└── README.md
---

## ▶️ How to Run Locally

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install flask flask-cors pandas numpy scikit-learn sentence-transformers
python app.py
```
Backend runs on → http://127.0.0.1:5000

### Frontend
```bash
cd frontend
npm install
npm start
```
Frontend runs on → http://localhost:3000

---

## ✨ Features
- 🛍️ Browse 15 products across multiple categories
- 🤖 Click any product to get instant AI recommendations
- 📊 Visual score bars showing similarity, collaborative and final scores
- ⚡ Hybrid ranking combining two ML approaches

---

## 📚 What I Learned
- How sentence embeddings convert text into vectors
- Building a user-product matrix for collaborative filtering
- Combining multiple ML signals into a hybrid ranking system
- Connecting a Flask API to a React frontend

---
