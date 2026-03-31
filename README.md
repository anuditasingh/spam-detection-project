

 Email Spam Detection System

 ## Project Title
**Email Spam Detection**


 Abstract 
 
Spam messages are unwanted communications that clutter inboxes and may contain harmful or misleading information. This project presents a Machine Learning-based system that classifies messages as **Spam** or **Not Spam**.

Using **Natural Language Processing (NLP)** techniques and the **Naive Bayes algorithm**, the system learns patterns from text data and predicts message categories with high accuracy. The project demonstrates how automation improves efficiency and reduces manual effort in filtering messages.

 Problem Statement 
 
Manual identification of spam messages is time-consuming and inefficient. Users often receive a large number of unwanted messages daily.

There is a need for an automated system that:
 Accurately classifies messages
 Reduces user effort
Improves message filtering efficiency

Objectives

 Develop an automated spam detection system
 Apply NLP techniques for text processing
 Train a machine learning model for classification
 Evaluate model performance

 Methodology

1. Data Collection – SMS Spam Dataset  
2. Data Preprocessing– Cleaning and formatting text  
3. Text Vectorization– Using CountVectorizer / TF-IDF  
4. Model Training – Multinomial Naive Bayes  
5. Model Evaluation – Accuracy, Precision, Recall  

 Tools & Technologies

  Python  
  Pandas  
  Scikit-learn
  NLP Techniques  
 CountVectorizer / TF-IDF  
  Multinomial Naive Bayes  

 Dataset

 Source: SMS Spam Collection Dataset  
 Total Records: ~5,500 messages  

 Features:
- `Label` → Spam / Ham  
- `Message` → Text content  

  Implementation

 Step 1: Install Required Libraries
```
pip install pandas scikit-learn nltk
````

 Step 2: Run the Program

```
python spam_detection.py
```

 Working

 The system reads the dataset
 Preprocesses the text (cleaning, stopword removal, stemming)
Converts text into numerical format using vectorization
Trains the model using Naive Bayes
Predicts whether a message is spam or not

Output Example

**Input:**

```
Win a free iPhone now!!!
```

**Output:**

```
Spam
```
 Results

  Accuracy: **approx 95% – 98%**
  Fast and efficient prediction
  Works well for short text messages

  Advantages

 Reduces manual effort
 Fast and reliable
 Easy to implement
 Beginner-friendly


Future Scope

 Develop a web application
 Use deep learning models (LSTM, BERT)
 Increase dataset size
Add multilingual support

 
Project Structure
```
spam-detection/

 spam_detection.py      # Main Python script
 spam.csv               # Dataset file
 README.md              # Project documentation
```
 Conclusion

The Email Spam Detection System successfully classifies messages using Machine Learning and NLP techniques. It demonstrates a practical and efficient solution to a real-world problem.


 Author

**Name:** Anudita Singh
**Registration Number:** 25BAI10221

 References

 Scikit-learn Documentation
 NLTK Documentation
SMS Spam Collection Dataset


