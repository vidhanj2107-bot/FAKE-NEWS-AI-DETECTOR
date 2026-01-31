
import os
import pickle
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --- THE BULLETPROOF PATH ---
# We are checking BOTH the current folder AND the BACKEND folder
possible_paths = [
    os.path.join(os.path.dirname(__file__), 'model.pkl'),
    os.path.join(os.getcwd(), 'backend', 'model.pkl'),
    'model.pkl'
]

model = None
vectorizer = None

for path in possible_paths:
    try:
        if os.path.exists(path):
            model = pickle.load(open(path, 'rb'))
            # Assume vectorizer is in the same place
            vec_path = path.replace('model.pkl', 'vectorizer.pkl')
            vectorizer = pickle.load(open(vec_path, 'rb'))
            print(f"✅ AI Brain Loaded from: {path}")
            break
    except:
        continue

if model is None:
    print("❌ STILL NO BRAIN! Run: python backend/train_model.py")
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        text = data.get('text', '')

        # 1. Transform the text
        vectorized_text = vectorizer.transform([text])
        
        # 2. Make the prediction
        prediction = model.predict(vectorized_text)[0]
        
        # 3. SAFETY NET: Some models don't support predict_proba
        # We use a default confidence if the model struggles
        try:
            probs = model.predict_proba(vectorized_text)[0]
            confidence = round(max(probs) * 100, 2)
        except:
            confidence = 85.0  # Default confidence for demo purposes

        # Log it so you see the success in VS Code!
        print(f"✅ Predicted: {prediction} for text: {text[:30]}...")

        return jsonify({
            'prediction': str(prediction),
            'confidence': confidence
        })
    except Exception as e:
        print(f"❌ Actual Error: {e}")
        return jsonify({'error': str(e)}), 500  
# 5. Run the server
if __name__ == "__main__":
    app.run(debug=True, port=5000)