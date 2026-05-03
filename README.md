# 🧬 Protein Enzyme Prediction using Machine Learning

## 📌 Project Overview
This project predicts whether a protein is an enzyme or not using machine learning. It uses protein features like length, hydrophobicity, molecular weight, and pI to train a classification model and provide predictions through an API.

## 🚀 Features
- Data preprocessing using Pandas
- Model training using Random Forest
- Flask API for predictions
- End-to-end ML pipeline

## 🧠 Tech Stack
- Python
- Pandas
- Scikit-learn
- Flask

## ⚙️ How to Run

### 1. Clone the repo
```bash
git clone https://github.com/cuteswetaprasad-gif/protein-enzyme-ml.git
cd protein-enzyme-ml
```

### 2. Install dependencies 
```bash
pip install -r requirements.txt
```

### 3. Run the server 
```bash
py -3.13 -m app.app
```

### 4. Test the API
```bash
py -3.13 test.py
```

## API Endpoint
POST /predict

Example Input
```json
{
    "Length": 210,
    "Hydrophobicity": 0.45,
    "Molecular_Weight": 23,
    "pI": 6.5
}
```

Example Output
```json
{
    "prediction": 0
}
```

## 🎯 Future Improvements
- Add a user interface (UI)
- Use real bioinformatics datasets
- Deploy the project on cloud 

## 💡 Author
Sweta Prasad

Bioinformatics Student | Aspiring ML Engineer  

