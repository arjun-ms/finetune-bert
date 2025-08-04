# 🚀 Offline Sentiment Classification API (FastAPI + DistilBERT)

This is a simple **offline** sentiment analysis API built using **FastAPI** and a locally loaded **DistilBERT** model. The model classifies input text into **Positive** or **Negative** sentiment.

---

## 📦 Features

- ✅ **FastAPI**-based backend
- ✅ **DistilBERT** for sentiment classification
- ✅ Works fully **offline** (tokenizer & model are locally saved)
- ✅ Returns sentiment label and confidence score
- ✅ Clean and lightweight inference API

---

## 🔧 Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/yourusername/offline-sentiment-api.git
   cd offline-sentiment-api
   ```

2. **Setting up a Virtual Environment**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Make sure you have the following locally saved files**:

   ```
   ./tokenizer/                        # Tokenizer folder
   ./sentiment_model/model_state.bin  # Trained DistilBERT model weights
   ```

---

## 🚀 Running the API

```bash
uvicorn app:app --reload
```

- Access docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Predict endpoint: `POST /predict`

### API Interface Example

![API Interface](assets/test-1.png)

_The image above shows the Swagger UI interface for testing the `/predict` endpoint. You can see the request body with sample text "I love to play football" and the response showing "Positive" sentiment with 0.8576 confidence._

---

![Example 2](assets/test-2.png)

_Here you can see the request body with sample text "This was the worst service I’ve ever experienced." and the response showing "Negative" sentiment with  0.9922 confidence._

---

## 🧪 Running Tests

### Prerequisites

Make sure you have the model files in place before running tests:

```
./tokenizer/                        # Tokenizer folder
./sentiment_model/model_state.bin  # Trained DistilBERT model weights
```

### Run Tests

```bash
# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run tests with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_app.py

# Run tests and generate HTML coverage report
pytest --cov=app --cov-report=html
```

### Test Coverage

The test suite includes:

- ✅ **Endpoint functionality** - Tests the `/predict` endpoint
- ✅ **Input validation** - Tests various text inputs and edge cases
- ✅ **Error handling** - Tests missing fields and invalid JSON
- ✅ **Response format** - Validates response structure and data types
- ✅ **Sentiment accuracy** - Tests clear positive/negative cases

---

## 📨 API Usage

### Endpoint

```
POST /predict
```

### Request Body (JSON)

```json
{
  "text": "I love this product! It's amazing."
}
```

### Response

```json
{
  "label": "Positive",
  "confidence": 0.9873
}
```

---

## 🧠 How It Works

1. Tokenizer and model are loaded from local directories (`./tokenizer`, `./sentiment_model/`).
2. Input text is tokenized and passed through a fine-tuned DistilBERT model.
3. The model returns a sentiment prediction and its associated confidence score.

---

## 📁 Project Structure

```
.
├── app.py                  # FastAPI app and classifier logic
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── tests/
│ └── test_app.py           # API test cases
├── tokenizer/
│ ├── special_tokens_map.json
│ ├── tokenizer_config.json
│ └── vocab.txt             # Tokenizer files (local)
├── sentiment_model/
│ └── model_state.bin       # Fine-tuned DistilBERT model
├── assets/
│ ├── test-1.png            # Reference or testing assets
│ └── test-2.png
├── .gitignore              # Git ignored files
└── venv/                   # Virtual environment (optional)

```



## 📌 Notes

- This API does **not** require internet — make sure the tokenizer and model files are downloaded and placed locally.
- The test suite requires the model files to be present in the correct locations.
- All dependencies are listed in `requirements.txt` and include testing frameworks like `pytest`.



## 👤 Author

[**Arjun M S**](https://arjun-ms.snapcv.me/)



## 🛡️ License

MIT License

