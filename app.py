from fastapi import FastAPI
from pydantic import BaseModel
import torch, torch.nn as nn, torch.nn.functional as F
from transformers import DistilBertTokenizer, DistilBertModel, DistilBertConfig

app = FastAPI(title="Offline Sentiment API")

class TextRequest(BaseModel):
    text: str

tokenizer = DistilBertTokenizer.from_pretrained("./tokenizer", local_files_only=True)

class SentimentClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        config = DistilBertConfig.from_pretrained("./tokenizer", local_files_only=True)
        self.bert = DistilBertModel(config)
        self.dropout = nn.Dropout(0.3)
        self.out = nn.Linear(config.hidden_size, 2)

    def forward(self, input_ids, attention_mask):
        hs = self.bert(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state
        cls = hs[:, 0]
        return self.out(self.dropout(cls))

model = SentimentClassifier()
model.load_state_dict(torch.load("./sentiment_model/model_state.bin", map_location="cpu"))
model.eval() 


def classify(text: str):
    enc = tokenizer.encode_plus(
        text, padding="max_length", max_length=128, truncation=True,
        return_attention_mask=True, return_tensors="pt"
    )
    with torch.no_grad():
        logits = model(enc["input_ids"], enc["attention_mask"])
        probs = F.softmax(logits, dim=1)
        pred = int(probs.argmax(dim=1))
        return {"label": ["Negative", "Positive"][pred], "confidence": round(probs[0][pred].item(), 4)}

@app.post("/predict")
async def predict(request: TextRequest):
    return classify(request.text)
