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
````

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Make sure you have the following locally saved files**:

   ```
   ./tokenizer/                        # Tokenizer folder
   ./sentiment_model/model_state.bin  # Trained DistilBERT model weights
   ```

---

## 🚀 Running the API

```bash
uvicorn app:app --reload
```

* Access docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* Predict endpoint: `POST /predict`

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
├── main.py                      # FastAPI app and classifier logic
├── tokenizer/                  # Local tokenizer files (e.g., vocab.json, tokenizer_config.json)
└── sentiment_model/
    └── model_state.bin         # Fine-tuned model state_dict
```

---

## 📌 Notes

* This API does **not** require internet — make sure the tokenizer and model files are downloaded and placed locally.

---

## 👤 Author

**Arjun M S**
[https://arjun-ms.snapcv.me/](https://arjun-ms.snapcv.me/)

---

## 🛡️ License

MIT License

```
