import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier

# 1. SMART PATH SETUP: Find the 'BACKEND' folder automatically
base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir, 'model.pkl')
vectorizer_path = os.path.join(base_dir, 'vectorizer.pkl')

# 2. DATASET: Headlines for the AI to learn from
data = {
    'text': [
        'The Reserve Bank of India kept interest rates steady.', 
        'NASA discovers new planet in a distant galaxy.',
        'The Prime Minister inaugurated the new bridge today.',
        'Scientists find water on Mars surface.',
        'YOU WON THE LOTTERY CLICK HERE FOR FREE MONEY NOW',
        'SECRET DOCTORS HATE THIS ONE WEIRD TRICK TO LIVE FOREVER',
        'ALIENS LANDED IN MUMBAI SUBURBS SHOCKING FOOTAGE',
        'Transfer 1000 dollars to this account to double your money'
    ],
    'label': ['REAL', 'REAL', 'REAL', 'REAL', 'FAKE', 'FAKE', 'FAKE', 'FAKE']
}
df = pd.DataFrame(data)

# 3. TRAINING: Turning text into math
tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
tfidf_train = tfidf_vectorizer.fit_transform(df['text'])

pac = PassiveAggressiveClassifier(max_iter=50)
pac.fit(tfidf_train, df['label'])

# 4. SAVING: Putting the 'Brain' in the right folder
with open(model_path, 'wb') as f:
    pickle.dump(pac, f)

with open(vectorizer_path, 'wb') as f:
    pickle.dump(tfidf_vectorizer, f)

print(f"✅ SUCCESS! Files saved in: {base_dir}")
print(f"Model size: {os.path.getsize(model_path)} bytes")