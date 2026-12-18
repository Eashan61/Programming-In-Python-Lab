
# File: step2_baseline_models.py
# Task 2: Implement 4 Baseline Machine Learning Models on Category Classification
# Models: Multinomial Naive Bayes, Logistic Regression, Linear SVM, Random Forest


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix

df = pd.read_csv('BanglaPSG_Preprocessed.csv')
X = df['Cleaned_Text']
y = df['Category']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

tfidf = TfidfVectorizer(ngram_range=(1, 1), max_features=5000, token_pattern=r'(?u)\b\w+\b')
X_train_vec = tfidf.fit_transform(X_train)
X_test_vec = tfidf.transform(X_test)

models = {
    'Multinomial Naive Bayes': MultinomialNB(alpha=1.0),
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Linear SVM': LinearSVC(random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
}

results = []
predictions = {}

for name, model in models.items():
    model.fit(X_train_vec, y_train)
    y_pred = model.predict(X_test_vec)
    predictions[name] = y_pred

    results.append({
        'Model': name,
        'Accuracy (%)': round(accuracy_score(y_test, y_pred) * 100, 2),
        'Macro Precision (%)': round(precision_score(y_test, y_pred, average='macro') * 100, 2),
        'Macro Recall (%)': round(recall_score(y_test, y_pred, average='macro') * 100, 2),
        'Macro F1-Score (%)': round(f1_score(y_test, y_pred, average='macro') * 100, 2)
    })

results_df = pd.DataFrame(results).sort_values(by='Macro F1-Score (%)', ascending=False)
print(results_df.to_string(index=False))

best_model_name = results_df.iloc[0]['Model']
print(f"\nClassification Report ({best_model_name}):")
print(classification_report(y_test, predictions[best_model_name]))

labels = sorted(y.unique())
cm = confusion_matrix(y_test, predictions[best_model_name], labels=labels)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels, yticklabels=labels)
plt.title(f'Confusion Matrix: {best_model_name}')
plt.xlabel('Predicted Category')
plt.ylabel('Actual Category')
plt.tight_layout()
plt.savefig('baseline_confusion_matrix.png', dpi=150)