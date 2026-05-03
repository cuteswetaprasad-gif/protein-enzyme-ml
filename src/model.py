import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def train_model():
    df = pd.read_csv("data/protein_data.csv")
    
    
    X = df[['Length','Hydrophobicity','Molecular_Weight','pI']]
    Y = df['Enzyme']
    
   
    model = RandomForestClassifier()
    model.fit(X, Y)
    
    return model