from flask import Flask, request, jsonify
import pandas as pd
from src.model import train_model

app = Flask(__name__)

model = train_model()

@app.route('/')
def home():
    return "Protein Enzyme Prediction API Running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    df = pd.DataFrame([data])
    prediction = model.predict(df)

    return jsonify({
        "prediction": int(prediction[0])
    })

if __name__ == '__main__':
    app.run(debug=True)