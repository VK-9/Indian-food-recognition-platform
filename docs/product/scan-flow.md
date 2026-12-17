# SVL-03 - Initial Food Image Input and Result Flow

## 1. Objective

The objective of this task is to build an initial food image input and result flow for the Indian Food Recognition application.

## 2. User Flow

1. User opens the food recognition application.
2. User selects a food image.
3. The application validates the image format and size.
4. The image is sent to the Flask backend.
5. The backend sends the image to the Gemini API.
6. Gemini analyzes the image and returns the result.
7. The application displays the food information.

## 3. Input Requirements

- Accept JPG, PNG and WEBP images.
- Maximum image size: 5 MB.
- Show an error for unsupported files.
- Allow the user to submit a selected food image.

## 4. Result Information

The application is designed to display:

- Food name
- Other visible food items
- Food category
- Cooking method
- Visible ingredients
- Estimated portion size
- Confidence level
- Uncertainty notes

## 5. Loading and Error Handling

- Show a loading message while the image is being analyzed.
- Display an error if no image is selected.
- Display an error for unsupported image formats.
- Handle Gemini API errors.
- Show a clear message if no food is detected.

## 6. Nutrition Information

Exact calories and nutritional values cannot be confirmed from an image alone.

Nutrition estimates should only be displayed when reliable food and serving information is available.

## 7. Current Limitations

- Similar-looking dishes may be identified incorrectly.
- Poor image quality can affect recognition.
- Exact ingredients and portion weight cannot always be identified.
- Gemini API requires an internet connection and a valid API key.
- Camera scanning is not included in the current basic implementation.

## 8. Testing

The application should be tested with:

- Different Indian food images.
- Unsupported file formats.
- Images larger than 5 MB.
- Unclear food images.
- Images without visible food.
- API errors and connection failures.

Test results and screenshots will be added as testing evidence.

**Status:** Test evidence has not yet been submitted. The code is merged but has not been independently verified by the project owner.

## 9. Expected Outcome

A working initial food image input and result flow that allows users to upload a food image and receive an AI-generated food recognition result or a clear error message.

## 10. How to Run

### Prerequisites

- Python 3.9 or later
- A Google Gemini API key
- Internet connection

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/VK-9/Indian-food-recognition-platform.git
cd Indian-food-recognition-platform

# 2. Create and activate a virtual environment (Windows)
python -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure the API key
#    Copy .env.example to .env and fill in your key
copy .env.example .env

# 5. Run the application
python src/app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

### Notes

- `.env` is ignored by `.gitignore` and must never be committed.
- `GEMINI_MODEL` is optional and defaults to `gemini-3.5-flash`.
- Maximum upload size is 5 MB; supported formats are JPG, PNG and WEBP.
