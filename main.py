import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = pd.DataFrame({
    'fever': [1,1,0,0,1,0,1,0,1,0],
    'cough': [1,0,1,0,1,1,0,0,1,0],
    'headache': [0,1,0,1,0,0,1,0,1,0],
    'disease': ['Flu','Viral Fever','Cold','Migraine','Flu','Cold','Viral Fever','Healthy','Flu','Healthy']
})

X = data[['fever','cough','headache']]
y = data['disease']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = DecisionTreeClassifier()
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))
print("Project Done - Medical Diagnosis")
