from flask import Flask, request, jsonify, render_template
import os
import time
from tools.ollama_client import OllamaConverter

app = Flask(__name__)
# Initialize LLM Converter
converter = OllamaConverter()

OUTPUT_DIR = "converted_tests"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    data = request.json
    java_code = data.get('source_code', '')
    
    if not java_code:
        return jsonify({"error": "No code provided"}), 400

    try:
        # Perform conversion
        converted_code = converter.convert(java_code)
        
        # Save to file (Requirement: "Delivery payload: convert into a new dirc and shown it in the UI")
        # Generate a filename timestamp
        timestamp = int(time.time())
        filename = f"test_{timestamp}.spec.ts"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(converted_code)
            
        return jsonify({
            "result": converted_code,
            "saved_path": filepath,
            "status": "success"
        })
        
    except Exception as e:
        return jsonify({"error": str(e), "status": "error"}), 500

@app.route('/run_test', methods=['POST'])
def run_test():
    data = request.json
    filename = data.get('filename')
    
    if not filename:
        return jsonify({"error": "No filename provided"}), 400
        
    filepath = os.path.join(OUTPUT_DIR, filename) # security risk in prod, ok for local tool
    
    # Check if node is installed
    import subprocess
    import shutil
    
    npx_path = shutil.which("npx")
    if not npx_path:
        return jsonify({
            "status": "error", 
            "output": "Error: 'npx' not found. Please install Node.js (which includes npm/npx) to run Playwright tests locally."
        })

    try:
        # Command: npx playwright test converted_tests/<filename>
        cmd = f"npx playwright test {filepath}"
        
        # If windows, shell=True is often required for npx
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        output = result.stdout + "\n" + result.stderr
        
        if result.returncode == 0:
            return jsonify({"status": "success", "output": output})
        else:
             # Even if it fails, we return the output which might contain the reason
             return jsonify({"status": "error", "output": output})

    except Exception as e:
        return jsonify({"status": "error", "output": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
