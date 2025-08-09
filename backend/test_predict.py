# test_predict.py
from bert_model import predict_scam

text = "Get paid $5000/week working from home! Click here to apply!"
label, confidence, keywords = predict_scam(text)
print(label, confidence, keywords)
