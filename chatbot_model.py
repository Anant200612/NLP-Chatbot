import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

data = pd.read_csv('training_data.csv')
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data['text'])
model = LogisticRegression()
model.fit(X, data['intent'])

pickle.dump(model, open('model.pkl','wb'))
pickle.dump(vectorizer, open('vectorizer.pkl','wb'))
print('Training complete')
