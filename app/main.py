from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

import nltk
import joblib
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)

app = FastAPI(
    title="Spam Classification Web App",
    version="1.0.0",
    docs_url=None,
    redoc_url=None
)

# Static & Templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# Load model
model = joblib.load("app/model/model.pkl")
word_features = joblib.load(
    "app/model/word_features.pkl"
)


def preprocess_text(text):

    # 1. Replace email addresses
    text = re.sub(r'\w+@[a-zA-Z_]+?\.[a-zA-Z]{2,3}', 'emailaddr', text)
    # 2. Replace URLs
    text = re.sub(r'http[s]?://\S+', 'webaddress', text)
    # 3. Replace money symbols
    text = re.sub(r'£|\$', 'moneysymb', text)
    # 4. Replace phone numbers
    text = re.sub(r'\b[2-9]\d{2}-\d{3}-\d{4}\b', 'phonenum', text)
    # 5. Replace numbers
    text = re.sub(r'\d+(\.\d+)?', 'num', text)
    # 6. Remove punctuation
    text = re.sub(r'[^\w\d\s]', ' ', text)
    # 7. Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    # 8. Trim & lowercase
    text = text.strip().lower()

    # 9. Stop words and stemming
    stop_words = set(stopwords.words('english'))
    ps = PorterStemmer()
    
    terms = [ps.stem(word) for word in text.split() if word not in stop_words]
    return ' '.join(terms)


def find_features(message):

    message = preprocess_text(message)

    words = word_tokenize(message)

    features = {}

    for word in word_features:
        features[word] = (
            word in words
        )

    return features


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "prediction": None,
            "message": ""
        }
    )


@app.post(
    "/predict",
    response_class=HTMLResponse
)
async def predict(
    request: Request,
    message: str = Form(...)
):

    try:

        features = find_features(
            message
        )

        prediction = model.classify(
            features
        )

        # labels
        if prediction == 0:
            result = "Ham"
            result_class = "ham"
        else:
            result = "Spam"
            result_class = "spam"

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "prediction": result,
                "result_class": result_class,
                "message": message
            }
        )

    except Exception as e:

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "prediction": str(e),
                "result_class": "error",
                "message": message
            }
        )


@app.get("/api/predict")
async def api_predict(text: str):

    features = find_features(
        text
    )

    prediction = model.classify(
        features
    )

    result = (
        "Ham"
        if prediction == 0
        else "Spam"
    )

    return {
        "text": text,
        "prediction": result
    }