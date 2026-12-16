from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
import joblib

# loading the dataset
iris = load_iris()
X = iris.data
y = iris.target


#Splitting the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = Pipeline([
    ('scaler', StandardScaler()),   
    ('classifier', LogisticRegression())  
])  

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

model_bundle = {
    'model': model,
    'target_names': iris.target_names
}

joblib.dump(model_bundle, 'iris_model.joblib')

print('Model saved successfully!')