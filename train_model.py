import pandas as pd
import pickle
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_excel("Dataset.xlsx")

# Clean columns
df.columns = df.columns.str.strip().str.lower()
df = df.dropna(subset=["section", "description", "case study"])
df["section"] = df["section"].astype(str)

# Combine text
df["text"] = df["description"] + " " + df["case study"]

X = df["text"]
y = df["section"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

models = {
    "Logistic Regression": Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", max_features=5000)),
        ("clf", LogisticRegression(max_iter=1000))
    ]),
    "Linear SVM": Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", max_features=5000)),
        ("clf", LinearSVC())
    ])
}

best_model = None
best_accuracy = 0
best_name = ""

for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"{name} Accuracy: {acc*100:.2f}%")

    if acc > best_accuracy:
        best_accuracy = acc
        best_model = model
        best_name = name

with open("ipc_section_model.pkl", "wb") as f:
    pickle.dump(best_model, f)

print(f"\nBest Model: {best_name}")
print(f"Saved as ipc_section_model.pkl with accuracy {best_accuracy*100:.2f}%")
