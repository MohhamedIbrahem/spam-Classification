<div align="center">
  <h1>📩 NLP Spam Classification API</h1>
  <p><i>An intelligent, machine-learning-powered web application and REST API built with FastAPI that detects and classifies text messages as either Spam or Ham.</i></p>
</div>

---

## 📖 Overview

This project is an end-to-end Machine Learning web application designed to identify spam messages using Natural Language Processing (NLP). It features a rigorously trained ensemble model, a robust text-preprocessing pipeline, and a beautifully designed, responsive web interface. 

The core application is built on **FastAPI**, serving both a user-friendly frontend (rendered via Jinja2) and a programmatic RESTful API endpoint for integrations.

## 🚀 Key Features

* **Advanced Text Preprocessing**: Robust NLP pipeline utilizing Regular Expressions and NLTK to standardize and sanitize raw text data.
* **High-Accuracy Ensemble Model**: Leverages an ensemble **Voting Classifier** trained on Scikit-Learn models, achieving state-of-the-art accuracy.
* **REST API & Web UI**: Includes a responsive, glassmorphism-styled frontend and a `/api/predict` endpoint for developers.
* **Production Ready**: Configured for direct deployment on modern cloud platforms.

---

## 🧠 Machine Learning Architecture

The model was trained on the famous **UCI SMS Spam Collection Dataset** containing 5,572 text messages. 

### 1. NLP Preprocessing Pipeline
Raw text messages are highly unstructured. Before feature extraction, every message is passed through a strict preprocessing pipeline:
1. **Entity Masking**: Regular expressions are used to replace sensitive or highly variable data with standardized tokens:
   - Email addresses $\rightarrow$ `emailaddr`
   - URLs and HTTP links $\rightarrow$ `webaddress`
   - Currency symbols (£, $) $\rightarrow$ `moneysymb`
   - Phone numbers $\rightarrow$ `phonenum`
   - Numeric values $\rightarrow$ `num`
2. **Sanitization**: Punctuation is stripped, extra spaces are removed, and text is converted to lowercase.
3. **Noise Reduction**: English stop-words (e.g., "the", "is", "at") are removed using `nltk.corpus.stopwords`.
4. **Stemming**: Words are reduced to their root form (e.g., "crazy" $\rightarrow$ "crazi") using the **Porter Stemmer**.

### 2. Model Evaluation
Multiple classification algorithms were evaluated during training. The final model utilizes an Ensemble approach to maximize precision and recall.

| Model | Accuracy |
|-------|----------|
| Support Vector Classifier (SVC) | 98.63% |
| Random Forest | 98.34% |
| Logistic Regression | 98.34% |
| Decision Tree | 97.12% |
| K-Nearest Neighbors (KNN) | 93.82% |
| **Ensemble (Voting Classifier)** | **98.34%** |

**Final Ensemble Metrics:**
* **Overall Accuracy**: ~98.34%
* **Spam Precision**: 100% (Zero false positives—no normal messages are flagged as spam)
* **Spam Recall**: 85% (Catches the vast majority of true spam)

---

## 🛠️ Technology Stack

* **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/), Uvicorn
* **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/), [NLTK](https://www.nltk.org/), Joblib
* **Frontend**: HTML5, CSS3 (Custom Glassmorphism Design), Jinja2 Templates
* **Environment**: Python 3.9+

---

## 💻 Local Setup & Installation

Follow these instructions to run the application locally on your machine.

**1. Clone the repository**
```bash
git clone https://github.com/YOUR-USERNAME/Nlp_Spam_Classification.git
cd Nlp_Spam_Classification
```

**2. Create a virtual environment (Optional but recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Start the Application**
```bash
uvicorn app.main:app --reload
```

**5. Access the Web UI**
Open your browser and navigate to `http://127.0.0.1:8000/`.

---

## 🌐 API Documentation

The application exposes a lightweight REST API that you can integrate into other services.

### `GET /api/predict`
Predicts whether a given text string is Spam or Ham.

**Parameters:**
* `text` (string, required): The message you want to classify.

**Example Request:**
```bash
curl -X GET "http://127.0.0.1:8000/api/predict?text=WINNER!!%20Claim%20your%20free%20prize%20now!"
```

**Example Response:**
```json
{
  "text": "WINNER!! Claim your free prize now!",
  "prediction": "Spam"
}
```

---

## 📈 Deployment
This project is configured to be easily deployed to modern cloud platforms like **Render**, **Railway**, or **Heroku**. 

Ensure your build command is set to `pip install -r requirements.txt` and your start command is set to `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.

---
<div align="center">
  <i>Developed with ❤️ for NLP and Machine Learning.</i>
</div>
