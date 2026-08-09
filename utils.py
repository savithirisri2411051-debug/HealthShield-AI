import pickle

heart_model = pickle.load(open("models/heart.pkl","rb"))
diabetes_model = pickle.load(open("models/diabetes.pkl","rb"))
kidney_model = pickle.load(open("models/kidney.pkl","rb"))

def predict_heart(data):
    return heart_model.predict_proba([data])[0][1]

def predict_diabetes(data):
    return diabetes_model.predict_proba([data])[0][1]

def predict_kidney(data):
    return kidney_model.predict_proba([data])[0][1]