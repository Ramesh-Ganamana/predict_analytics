from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from utils.file_loader import load_files
from utils.analysis import generate_ai_response

load_dotenv()
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'data/'

available_files = load_files(app.config['UPLOAD_FOLDER'])

@app.route('/')
def home():
    return render_template('index.html', files=list(available_files.keys()))

@app.route('/analyze', methods=['POST'])
def analyze():
    if not GEMINI_API_KEY:
        return jsonify({"response": "API key missing. Check .env file.", "is_chart": False})
    question = request.json.get('question')
    response, is_chart = generate_ai_response(question, available_files, GEMINI_API_KEY)
    return jsonify({"response": response, "is_chart": is_chart})

if __name__ == "__main__":
    app.run(debug=True)