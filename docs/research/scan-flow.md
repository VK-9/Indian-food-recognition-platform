# SVL-03 - Initial Food Image Input and Result Flow

## 1. Objective

The objective of this task is to build an initial food image input and result flow for the Indian Food Recognition application.

## 2. User Flow

1. User opens the food recognition application.
2. User selects or captures a food image.
3. The application validates the image format and size.
4. The image is sent to the Flask backend.
5. The backend sends the image to the Gemini API.
6. Gemini analyzes the image and returns the result.
7. The application displays the food information or an error message.

## 3. Input Requirements

- Accept JPG, PNG and WEBP images.
- Maximum image size: 5 MB.
- Validate the uploaded image.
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

## 7. Run Instructions

1. Clone or open the project repository.
2. Install the required Python packages using the requirements file.
3. Create a `.env` file in the project root.
4. Add the Gemini API key and model configuration to the `.env` file.
5. Run the application from the project root:

   `python docs/research/src/app.py`

6. Open `http://127.0.0.1:5000` in a browser.

Do not upload the `.env` file or API key to GitHub.

## 8. Testing Results

| Test | Status |
|---|---|
| Application starts successfully | Passed |
| Food image upload | Passed |
| Food name recognition | Passed |
| Visible ingredients identification | Passed |
| Unsupported file format | Pending |
| Image larger than 5 MB | Pending |
| Image without visible food | Pending |
| API and connection failure handling | Pending |

## 9. Current Limitations

- Similar-looking dishes may be identified incorrectly.
- Poor image quality can affect recognition.
- Exact ingredients and portion weight cannot always be identified.
- Gemini API requires an internet connection and a valid API key.
- Camera input depends on browser and device support and needs further testing.
- AI-generated results may not always be accurate.

## 10. Expected Outcome

A working initial food image input and result flow that allows users to upload a food image and receive an AI-generated food recognition result or a clear error message.