
# File: step1_preprocessing.py
# Task 1: Data Preprocessing (BanglaPSG Grievance Dataset)
# 1. Load raw Excel dataset and drop irrelevant index column ('No.').
# 2. Standardize target labels ('Category' & 'Severity') by stripping extra spaces/casing.
# 3. Handle missing values by dropping rows with null 'Severity' (4 rows removed).
# 4. Normalize Bangla Unicode (NFC), strip URLs, punctuation, and digits.
# 5. Remove high-frequency Bangla stopwords to reduce vocabulary noise.
# 6. Deduplicate identical (Cleaned_Text, Category) pairs to prevent data leakage.


import re
import unicodedata
import numpy as np
import pandas as pd

BANGLA_STOPWORDS = {
    'অতএব', 'অথচ', 'অথবা', 'অনুযায়ী', 'অনেক', 'অনেকে', 'অনেকেই', 'অন্তত', 'অন্য', 'অবধি',
    'অবশ্য', 'অর্থাত', 'আই', 'আগামী', 'আগে', 'আগেই', 'আছে', 'আজ', 'আপনার', 'আপনি', 'আবার',
    'আমরা', 'আমাকে', 'আমাদের', 'আমার', 'আমি', 'আর', 'আরও', 'ই', 'ইত্যাদি', 'উচিত', 'উপর',
    'উপরে', 'এ', 'এই', 'একই', 'একটি', 'একবার', 'এখন', 'এখনও', 'এখানে', 'এটা', 'এটি', 'এত',
    'এবং', 'এবার', 'এমন', 'এর', 'এসে', 'ঐ', 'ও', 'ওই', 'কত', 'কবে', 'করছে', 'করছেন', 'করতে',
    'করবে', 'করবেন', 'করলে', 'করা', 'করার', 'করি', 'করে', 'করেছে', 'করেন', 'কাছে', 'কাজ',
    'কারণ', 'কি', 'কিংবা', 'কিছু', 'কিন্তু', 'কী', 'কে', 'কেউ', 'কেন', 'কোন', 'কোনো', 'খুব',
    'গিয়ে', 'গিয়ে', 'গুলি', 'গুলো', 'গেছে', 'ছাড়া', 'ছিল', 'ছিলেন', 'জন্য', 'জানা', 'টি',
    'ঠিক', 'তখন', 'তবে', 'তা', 'তাই', 'তাকে', 'তাদের', 'তার', 'তারপর', 'তারা', 'তাহলে', 'তিনি',
    'তুমি', 'তো', 'তোমার', 'থাকবে', 'থাকা', 'থাকে', 'থেকে', 'দিকে', 'দিতে', 'দিন', 'দিয়ে',
    'দিয়ে', 'দুই', 'দেওয়া', 'দেওয়া', 'দেখা', 'দেখে', 'দেন', 'দেয়', 'দ্বারা', 'ধরে', 'নতুন',
    'নয়', 'নয়', 'না', 'নাই', 'নাকি', 'নিজে', 'নিজেই', 'নিজেদের', 'নিজের', 'নিতে', 'নিয়ে',
    'নিয়ে', 'নেই', 'পর', 'পরে', 'পর্যন্ত', 'পাওয়া', 'পারে', 'পারেন', 'প্রতি', 'প্রথম', 'প্রায়',
    'প্রায়', 'ফলে', 'বলতে', 'বলা', 'বলে', 'বলেন', 'বসে', 'বা', 'বার', 'বিভিন্ন', 'বেশ', 'বেশি',
    'ভাবে', 'মতো', 'মধ্যে', 'মনে', 'মাত্র', 'মাধ্যমে', 'যখন', 'যত', 'যদি', 'যা', 'যাওয়া',
    'যাওয়া', 'যাতে', 'যায়', 'যার', 'যারা', 'যে', 'যেখানে', 'যেন', 'যেমন', 'রয়েছে', 'রাখা',
    'রেখে', 'শুধু', 'শুরু', 'সঙ্গে', 'সব', 'সবার', 'সমস্ত', 'সহ', 'সাধারণ', 'সামনে', 'সে',
    'সেই', 'সেখানে', 'সেটা', 'হওয়া', 'হওয়া', 'হচ্ছে', 'হতে', 'হবে', 'হবেন', 'হয়', 'হয়',
    'হয়ে', 'হয়ে', 'হয়েছে', 'হয়েছে', 'হল', 'হলে', 'হলো', 'হোক'
}

def preprocess_bangla_text(text, remove_stopwords=True, remove_digits=True):
    text = unicodedata.normalize('NFC', str(text))
    text = re.sub(r'http\S+|www\.\S+|<.*?>', ' ', text)
    text = re.sub(r'[।,.;:!?\'\"\(\)\[\]\{\}\-\—\–\/\\@#$%^&*_+=~`<>|]', ' ', text)
    if remove_digits:
        text = re.sub(r'[0-9০-৯]+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    if remove_stopwords:
        text = ' '.join([w for w in text.split() if w not in BANGLA_STOPWORDS])
    return text

if __name__ == '__main__':
    xls = pd.ExcelFile('BanglaPSG-Grievance-Dataset.xlsx')
    df = pd.read_excel('BanglaPSG-Grievance-Dataset.xlsx', sheet_name=xls.sheet_names[0])

    df_clean = df.drop(columns=['No.']).copy()
    df_clean['Category'] = df_clean['Category'].astype(str).str.strip().str.replace(r'\s+', ' ', regex=True)
    df_clean['Severity'] = df_clean['Severity'].apply(lambda x: str(x).strip().capitalize() if pd.notnull(x) else np.nan)
    df_clean = df_clean.dropna(subset=['Severity']).reset_index(drop=True)

    df_clean['Cleaned_Text'] = df_clean['Grievance Text'].apply(preprocess_bangla_text)
    df_clean = df_clean[df_clean['Cleaned_Text'].str.len() > 0]
    df_clean = df_clean.drop_duplicates(subset=['Cleaned_Text', 'Category']).reset_index(drop=True)

    df_clean.to_csv('BanglaPSG_Preprocessed.csv', index=False)
    print(f"Saved BanglaPSG_Preprocessed.csv with {len(df_clean)} rows.")