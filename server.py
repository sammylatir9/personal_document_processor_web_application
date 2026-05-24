# ==========================================
# IMPORT REQUIRED LIBRARIES
# ==========================================

from flask import Flask, render_template, request, jsonify
import os

# Import functions from engine.py
from engine import process_pdf, ask_question


# ==========================================
# CREATE FLASK APPLICATION
# ==========================================

app = Flask(__name__)


# ==========================================
# CREATE PDF UPLOAD FOLDER
# ==========================================

UPLOAD_FOLDER = "uploads"

# Automatically create uploads folder
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Save upload path into Flask configuration
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ==========================================
# HOME PAGE ROUTE
# ==========================================

@app.route("/")
def home():

    # Render chatbot interface
    return render_template("index.html")


# ==========================================
# PDF UPLOAD ROUTE
# ==========================================

@app.route("/upload", methods=["POST"])
def upload_pdf():

    try:

        # ----------------------------------
        # CHECK WHETHER PDF EXISTS
        # ----------------------------------

        if "pdf" not in request.files:

            return jsonify({
                "message": "No PDF file uploaded."
            })


        # ----------------------------------
        # GET PDF FILE
        # ----------------------------------

        pdf_file = request.files["pdf"]


        # ----------------------------------
        # VALIDATE FILENAME
        # ----------------------------------

        if pdf_file.filename == "":

            return jsonify({
                "message": "Empty filename."
            })


        # ----------------------------------
        # CREATE FILE PATH
        # ----------------------------------

        pdf_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            pdf_file.filename
        )


        # ----------------------------------
        # SAVE PDF
        # ----------------------------------

        pdf_file.save(pdf_path)

        print("PDF uploaded successfully")


        # ----------------------------------
        # PROCESS PDF
        # ----------------------------------

        process_pdf(pdf_path)

        return jsonify({
            "message": "PDF successfully processed."
        })


    except Exception as e:

        print("UPLOAD ERROR:")
        print(str(e))

        return jsonify({
            "message": f"Upload Error: {str(e)}"
        })


# ==========================================
# CHAT ROUTE
# ==========================================

@app.route("/chat", methods=["POST"])
def chat():

    try:

        # ----------------------------------
        # RECEIVE JSON DATA
        # ----------------------------------

        data = request.get_json()

        print("Received Data:", data)


        # ----------------------------------
        # VALIDATE JSON
        # ----------------------------------

        if not data:

            return jsonify({
                "response": "No JSON data received."
            })


        # ----------------------------------
        # EXTRACT USER MESSAGE
        # ----------------------------------

        user_message = data.get("message")


        # ----------------------------------
        # VALIDATE USER MESSAGE
        # ----------------------------------

        if not user_message:

            return jsonify({
                "response": "Please enter a message."
            })

        print("User Message:", user_message)


        # ----------------------------------
        # GENERATE RESPONSE
        # ----------------------------------

        response = ask_question(user_message)

        return jsonify({
            "response": response
        })


    except Exception as e:

        print("CHAT ERROR:")
        print(str(e))

        return jsonify({
            "response": f"Server Error: {str(e)}"
        })


# ==========================================
# START FLASK SERVER
# ==========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=7860
    )