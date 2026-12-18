
import os
from io import BytesIO

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

load_dotenv()

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_FORMATS = {
    "JPEG": "image/jpeg",
    "PNG": "image/png",
    "WEBP": "image/webp"
}

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cal AI - Indian Food Recognition</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f8;
            margin: 0;
            padding: 30px 15px;
            color: #222;
        }

        .container {
            max-width: 650px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 14px;
            box-shadow: 0 3px 15px rgba(0,0,0,0.08);
        }

        h1 {
            text-align: center;
            color: #243b53;
        }

        .description {
            text-align: center;
            color: #667085;
        }

        input[type="file"] {
            width: 100%;
            margin: 20px 0;
        }

        button {
            width: 100%;
            padding: 13px;
            background: #2463eb;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
        }

        button:disabled {
            background: #8ba8ed;
            cursor: not-allowed;
        }

        #preview {
            display: none;
            max-width: 100%;
            max-height: 300px;
            margin: 15px auto;
            border-radius: 10px;
        }

        .result, .error {
            margin-top: 22px;
            padding: 18px;
            border-radius: 9px;
            white-space: pre-wrap;
            line-height: 1.6;
        }

        .result {
            background: #eef7f0;
            border: 1px solid #b7dfc0;
        }

        .error {
            background: #fff0f0;
            border: 1px solid #efb3b3;
            color: #a32121;
        }

        #loading {
            display: none;
            text-align: center;
            margin-top: 18px;
            color: #2463eb;
        }

        .note {
            font-size: 13px;
            color: #667085;
            margin-top: 15px;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>Cal AI</h1>
        <p class="description">
            Indian Food Recognition
        </p>

        <form id="uploadForm" action="/analyze"
              method="POST" enctype="multipart/form-data">

            <label for="image">
                Select or capture a food image:
            </label>

            <input
                type="file"
                id="image"
                name="image"
                accept="image/jpeg,image/png,image/webp"
                capture="environment"
                required
            >

            <img id="preview" alt="Selected food image preview">

            <button type="submit" id="submitButton">
                Analyze Food
            </button>
        </form>

        <div id="loading">
            Please wait. Analyzing your food image...
        </div>

        {% if result %}
        <div class="result">
            <h3>Food Recognition Result</h3>
            {{ result }}
        </div>
        {% endif %}

        {% if error %}
        <div class="error">
            {{ error }}
        </div>
        {% endif %}

        <p class="note">
            Note: AI predictions may not always be accurate.
            Exact calories and nutrition values are not provided
            from image recognition alone.
        </p>
    </div>

    <script>
        const imageInput = document.getElementById("image");
        const preview = document.getElementById("preview");
        const form = document.getElementById("uploadForm");
        const loading = document.getElementById("loading");
        const submitButton = document.getElementById("submitButton");

        imageInput.addEventListener("change", function () {
            const file = this.files[0];

            if (!file) {
                preview.style.display = "none";
                return;
            }

            const allowedTypes = [
                "image/jpeg",
                "image/png",
                "image/webp"
            ];

            if (!allowedTypes.includes(file.type)) {
                alert("Please select a JPG, PNG or WEBP image.");
                this.value = "";
                preview.style.display = "none";
                return;
            }

            if (file.size > 5 * 1024 * 1024) {
                alert("Image must be smaller than 5 MB.");
                this.value = "";
                preview.style.display = "none";
                return;
            }

            preview.src = URL.createObjectURL(file);
            preview.style.display = "block";
        });

        form.addEventListener("submit", function () {
            loading.style.display = "block";
            submitButton.disabled = true;
            submitButton.textContent = "Analyzing...";
        });
    </script>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML)


@app.route("/analyze", methods=["POST"])
def analyze():

    image = request.files.get("image")

    if not image or not image.filename:
        return render_template_string(
            HTML, error="Please select a food image."
        ), 400

    if image.mimetype not in ALLOWED_FORMATS.values():
        return render_template_string(
            HTML, error="Only JPG, PNG and WEBP images are supported."
        ), 400

    image_data = image.read()

    if not image_data:
        return render_template_string(
            HTML, error="The selected image is empty."
        ), 400

    if len(image_data) > 5 * 1024 * 1024:
        return render_template_string(
            HTML, error="Image must be smaller than 5 MB."
        ), 400

    try:
        with Image.open(BytesIO(image_data)) as uploaded_image:
            image_format = uploaded_image.format

            if image_format not in ALLOWED_FORMATS:
                raise ValueError("Unsupported image format.")

            uploaded_image.verify()

        mime_type = ALLOWED_FORMATS[image_format]

    except Exception:
        return render_template_string(
            HTML, error="The uploaded file is not a valid supported image."
        ), 400

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return render_template_string(
            HTML, error="Gemini API key is missing. Please configure GEMINI_API_KEY."
        ), 500

    try:
        client = genai.Client(api_key=api_key)

        prompt = """
        Identify the food visible in this image.

        Return these details in simple, short lines:

        Food: Main food name
        Other items: Other visible food items
        Category: Food category
        Cooking: Likely cooking method
        Ingredients: Clearly visible ingredients
        Portion: Small, medium or large estimate
        Confidence: Low, Medium or High
        Note: Mention uncertainty if the food is unclear.

        Rules:
        - Do not invent food items or ingredients.
        - Do not claim exact ingredients if they cannot be seen.
        - Do not estimate exact calories, grams or nutrition values.
        - If no food is visible, clearly say "No food detected".
        - If the prediction is uncertain, explain why.
        - Keep the answer short and easy to understand.
        """

        image_part = types.Part.from_bytes(
            data=image_data,
            mime_type=mime_type
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[prompt, image_part]
        )

        result = (response.text or "").strip()

        if not result:
            return render_template_string(
                HTML, error="No recognition result was received. Please try again."
            ), 502

        return render_template_string(HTML, result=result)

    except Exception:
        app.logger.exception("Food recognition request failed.")

        return render_template_string(
            HTML,
            error="Food recognition service is currently unavailable. Please try again."
        ), 502


@app.errorhandler(413)
def file_too_large(error):
    return render_template_string(
        HTML, error="Image must be smaller than 5 MB."
    ), 413


if __name__ == "__main__":
    app.run(debug=False)

