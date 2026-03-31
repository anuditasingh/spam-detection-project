
# IMPORT LIBRARIES

import pandas as pd
import re
import string
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk


nltk.download('stopwords')


stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))


# TEXT PREPROCESSING FUNCTION

def preprocesstext (text):
    text = text.lower()
    text = re.sub(r'\d+', '', text)  # remove numbers
    text = text.translate(str.maketrans('', '', string.punctuation))  # remove punctuation
    
    words = text.split()
    words = [stemmer.stem(word) for word in words if word not in stop_words]
    
    return " ".join(words)



datataken = pd.read_csv("spam.csv", encoding='latin-1')

datataken = datataken[['v1', 'v2']]


datataken.columns = ['label', 'message']


datataken['label'] = datataken['label'].map({'ham': 0, 'spam': 1})

# Apply preprocessing
datataken['message'] = datataken['message'].apply(preprocesstext)



# TRAIN-TEST SPLIT

X_train, X_test, y_train, y_test = train_test_split(
    datataken['message'], datataken['label'], test_size=0.2, random_state=42
)


# TF-IDF VECTORIZATION

vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)


# TRAIN MODEL
model = MultinomialNB(alpha=0.1)
model.fit (X_train_vec, y_train)


# MODEL EVALUATION
y_pred = model.predict(X_test_vec)

print ("Accuracy  :", accuracy_score (y_test, y_pred))
print ("\nClassification Report :\n", classification_report (y_test, y_pred))
print ("\nConfusion Matrix :\n", confusion_matrix (y_test, y_pred))


# PREDICTION FUNCTION

def predict_spam(text):
    processed_text = preprocesstext (text)
    text_vec = vectorizer.transform ([processed_text])
    result = model.predict (text_vec)
    
    return "Alert !!! Can be a Spam " if result[0] == 1 else "Safe ! Not Spam"


# USER INPUT LOOP

print ("\n Spam Detection System (type 'exit' to quit)\n")

while True:
    user_input = input ("Enter your message you want to predict spam or not spam: ")
    
    if  user_input.lower() == "exit":
        print("Exiting program, Thanks for visiting us")
        break
    
    prediction = predict_spam(user_input)
    print("Prediction:", prediction)
    print("-" * 50)