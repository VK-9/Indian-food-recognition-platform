# SVL-03 - Initial Food Image Input and Result Flow

## 1. Objective

The objective of this task is to build an initial food image input and result flow for the Indian Food Recognition application.

## 2. User Flow

1. User opens the food recognition application.
2. User selects a food image.
3. The application checks the image format and size.
4. The image is sent to the Flask backend.
5. The backend sends the image to the Gemini API.
6. Gemini analyzes the image and returns the result.
7. The application displays the food information or an error message.

## 3. Input Requirements

- Supports JPG, PNG and WEBP images.
- Maximum image size is 5 MB.
- Checks the uploaded image format.
- Displays an error for unsupported files.
- Allows users to select and submit a food image.

## 4. Result Information

The application can display:

- Food name
- Other visible food items
- Food category
- Cooking method
- Visible ingredients
- Estimated portion size
- Confidence level
- Uncertainty notes

## 5. Loading and Error Handling

- Displays a loading message during image analysis.
- Shows an error if no image is selected.
- Handles unsupported image formats.
- Handles Gemini API errors.
- Displays a message when no food is detected.

## 6. Nutrition Information

Exact calories and nutritional values cannot be confirmed from an image alone.

Nutrition estimates should only be provided when reliable food and serving information is available.

## 7. Run Instructions

1. Open the project in VS Code.
2. Install the required Python packages.
3. Create a `.env` file in the project root.
4. Add the Gemini API key and model configuration.
5. Run the application from the project root:

   `python docs/research/src/app.py`

6. Open the following address in a browser:

   `http://127.0.0.1:5000`

**Note:** Do not upload the `.env` file or API key to GitHub.

## 8. Testing Results

| Test | Observation |
|---|---|
| Application startup | Application opened successfully |
| Food image recognition | Food name and ingredients were displayed |
| Large image validation | Error displayed for an image larger than 5 MB |
| No food image | No food detected message displayed |
| Invalid API key | Service unavailable message displayed |
| Unsupported file format | Error displayed for unsupported files  |

## 9. Current Limitations

- Similar-looking dishes may be identified incorrectly.
- Poor image quality can affect recognition.
- Exact ingredients and portion weight cannot always be identified.
- Gemini API requires an internet connection and a valid API key.
- Camera input depends on browser and device support.
- AI-generated results may not always be accurate.

## 10. Expected Outcome

A working initial food image input and result flow that allows users to upload a food image and receive an AI-generated food recognition result or a clear error message.