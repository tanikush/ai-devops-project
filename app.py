from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from transformers import pipeline
import json
import datetime
import re

app = Flask(__name__)
CORS(app)

# Initialize AI models
sentiment_analyzer = pipeline("sentiment-analysis")
text_classifier = pipeline("zero-shot-classification")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze-logs', methods=['POST'])
def analyze_logs():
    data = request.json
    log_text = data.get('logs', '')
    
    # Extract log levels
    log_levels = re.findall(r'(ERROR|WARN|INFO|DEBUG)', log_text)
    
    # Analyze sentiment
    sentiment = sentiment_analyzer(log_text[:512])  # Limit text length
    
    # Classify log type
    candidate_labels = ["error", "warning", "info", "security", "performance"]
    classification = text_classifier(log_text[:512], candidate_labels)
    
    result = {
        'timestamp': datetime.datetime.now().isoformat(),
        'log_levels': {
            'ERROR': log_levels.count('ERROR'),
            'WARN': log_levels.count('WARN'),
            'INFO': log_levels.count('INFO'),
            'DEBUG': log_levels.count('DEBUG')
        },
        'sentiment': sentiment[0],
        'classification': classification,
        'summary': f"Analyzed {len(log_text)} characters with {len(log_levels)} log entries"
    }
    
    return jsonify(result)

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'ai_models': 'loaded'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)