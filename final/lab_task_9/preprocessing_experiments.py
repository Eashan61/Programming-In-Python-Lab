
# File: step3_preprocessing_experiments.py
# Task 3: Trial-and-Error Preprocessing & Feature Engineering Across All 4 Models
# Imports preprocess_bangla_text directly from step1_preprocessing.py


import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from step1_preprocessing import preprocess_bangla_text

df = pd.read_csv('BanglaPSG_Preprocessed.csv')

BANGLA_SUFFIXES = [
    'গুলোর', 'গুলোকে', 'গুলোতে', 'গুলো', 'গুলির', 'গুলি',
    'দেরকে', 'দের', 'য়ের', 'এর', 'কে', 'তে', 'য়', 'টা', 'টি', 'খানা', 'খানি'
]

def stem_bangla_word(word):
    for suffix in BANGLA_SUFFIXES:
        if len(word) > len(suffix) + 2 and word.endswith(suffix):
            return word[:-len(suffix)]
    return word

def apply_stemming(text):
    return ' '.join([stem_bangla_word(w) for w in str(text).split()])

def clean_and_stem(text):
    cleaned = preprocess_bangla_text(text, remove_stopwords=True, remove_digits=True)
    return apply_stemming(cleaned)

train_idx, test_idx = train_test_split(
    df.index, test_size=0.20, random_state=42, stratify=df['Category']
)
y_train = df.loc[train_idx, 'Category']
y_test = df.loc[test_idx, 'Category']

trials = [
    ('Trial 1: Raw Unigrams', lambda s: s.astype(str),
     TfidfVectorizer(ngram_range=(1, 1), max_features=5000, token_pattern=r'(?u)\b\w+\b')),
    ('Trial 2: Cleaned + Stopwords', lambda s: s.apply(preprocess_bangla_text),
     TfidfVectorizer(ngram_range=(1, 1), max_features=5000, token_pattern=r'(?u)\b\w+\b')),
    ('Trial 3: Cleaned + Stemming', lambda s: s.apply(clean_and_stem),
     TfidfVectorizer(ngram_range=(1, 1), max_features=5000, token_pattern=r'(?u)\b\w+\b')),
    ('Trial 4: Word (1,2) + Sublinear TF', lambda s: s.apply(preprocess_bangla_text),
     TfidfVectorizer(ngram_range=(1, 2), max_features=12000, sublinear_tf=True, min_df=2, token_pattern=r'(?u)\b\w+\b')),
    ('Trial 5: Stemmed + Word (1,2) + Char (3,5)', lambda s: s.apply(clean_and_stem),
     FeatureUnion([
         ('word', TfidfVectorizer(ngram_range=(1, 2), max_features=10000, sublinear_tf=True, min_df=2, token_pattern=r'(?u)\b\w+\b')),
         ('char', TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5), max_features=15000, sublinear_tf=True, min_df=3))
     ]))
]

records = []
for trial_name, text_fn, vectorizer in trials:
    processed = text_fn(df['Grievance Text'])
    X_tr = vectorizer.fit_transform(processed.loc[train_idx])
    X_te = vectorizer.transform(processed.loc[test_idx])

    models = {
        'Multinomial NB': MultinomialNB(alpha=0.5),
        'Logistic Regression': LogisticRegression(C=2.0, max_iter=1000, random_state=42),
        'Linear SVM': LinearSVC(C=0.5, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    }

    for model_name, clf in models.items():
        clf.fit(X_tr, y_train)
        preds = clf.predict(X_te)
        records.append({
            'Trial': trial_name,
            'Model': model_name,
            'Accuracy (%)': round(accuracy_score(y_test, preds) * 100, 2),
            'Macro F1 (%)': round(f1_score(y_test, preds, average='macro') * 100, 2)
        })

exp_df = pd.DataFrame(records)
pivot_acc = exp_df.pivot(index='Trial', columns='Model', values='Accuracy (%)')
pivot_f1 = exp_df.pivot(index='Trial', columns='Model', values='Macro F1 (%)')

print("=== Accuracy (%) Across Preprocessing Trials ===")
print(pivot_acc.to_string())
print("\n=== Macro F1-Score (%) Across Preprocessing Trials ===")
print(pivot_f1.to_string())

pivot_acc.to_csv('experiment_results_accuracy.csv')
pivot_f1.to_csv('experiment_results_f1.csv')