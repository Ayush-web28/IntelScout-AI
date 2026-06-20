import os
import sys
from flask import Flask, render_template, request, jsonify, send_from_directory
from dotenv import load_dotenv

# Ensure the root dir is in python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.orchestrator import Orchestrator

load_dotenv()

app = Flask(__name__)
REPORTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")

if not os.path.exists(REPORTS_DIR):
    os.makedirs(REPORTS_DIR)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/research", methods=["POST"])
def trigger_research():
    data = request.get_json() or {}
    competitors_str = data.get("competitors", "")
    
    if not competitors_str.strip():
        return jsonify({"success": False, "error": "Competitor list cannot be empty."}), 400
        
    competitors = [c.strip() for c in competitors_str.split(",") if c.strip()]
    
    try:
        orchestrator = Orchestrator()
        result = orchestrator.run_pipeline(competitors, output_dir=REPORTS_DIR)
        return jsonify(result)
    except Exception as e:
        print(f"Error executing pipeline: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/reports", methods=["GET"])
def get_reports():
    try:
        files = []
        if os.path.exists(REPORTS_DIR):
            for file in os.listdir(REPORTS_DIR):
                if file.endswith(".md"):
                    filepath = os.path.join(REPORTS_DIR, file)
                    creation_time = os.path.getctime(filepath)
                    files.append({
                        "filename": file,
                        "created_at": creation_time,
                        "size": os.path.getsize(filepath)
                    })
            # Sort by creation time descending
            files.sort(key=lambda x: x["created_at"], reverse=True)
        return jsonify({"success": True, "reports": files})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/reports/<filename>", methods=["GET"])
def get_report_content(filename):
    # Security: check if file is markdown and in the correct folder
    if not filename.endswith(".md") or ".." in filename or "/" in filename or "\\" in filename:
        return jsonify({"success": False, "error": "Invalid filename"}), 400
        
    filepath = os.path.join(REPORTS_DIR, filename)
    if not os.path.exists(filepath):
        return jsonify({"success": False, "error": "Report not found"}), 404
        
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        return jsonify({"success": True, "filename": filename, "content": content})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/reports/download/<filename>", methods=["GET"])
def download_report(filename):
    if not filename.endswith(".md") or ".." in filename or "/" in filename or "\\" in filename:
        return "Invalid filename", 400
    return send_from_directory(REPORTS_DIR, filename, as_attachment=True)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
