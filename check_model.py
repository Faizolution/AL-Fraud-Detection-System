import joblib

model = joblib.load("model/fraud_detection_pipeline.pkl")

encoder = model.named_steps["prep"].named_transformers_["cat"]

print("Transaction types learned by the model:")
print(encoder.categories_[0])