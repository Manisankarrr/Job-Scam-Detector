# bert_model.py
from transformers import BertTokenizer, BertForSequenceClassification
import torch
import torch.nn.functional as F

# Load model
model_path = "./bert_model"
print("[INFO] Loading tokenizer...")
tokenizer = BertTokenizer.from_pretrained(model_path)
print("[INFO] Loading model...")
model = BertForSequenceClassification.from_pretrained(model_path)
model.eval()

def predict_scam(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = F.softmax(outputs.logits, dim=1)
        pred = torch.argmax(probs, dim=1).item()
        confidence = round(probs[0][pred].item() * 100, 2)
        label = "scam" if pred == 1 else "not_scam"

    # Add some heuristic keywords
    scam_keywords = ["registration fee", "click here", "telegram", "urgent hiring", "processing fee", "$$$"]
    found_keywords = [kw for kw in scam_keywords if kw in text.lower()]

    return label, confidence, found_keywords

