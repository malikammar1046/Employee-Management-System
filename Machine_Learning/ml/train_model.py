import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv("burnout_dataset.csv")

X = df.drop("burnout_level", axis=1)
y = df["burnout_level"]


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

pickle.dump(model, open("burnout_model.pkl", "wb"))

print("Model trained and saved successfully")
