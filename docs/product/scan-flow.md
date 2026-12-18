# SVL-03 - Initial Food Image Input and Result Flow

## 1. Objective

The objective of this task is to build an initial application flow that accepts a food image and displays its recognition result.

## 2. Technology Used

- **Programming Language:** Python,HTML
- **Backend Framework:** Flask
- **AI Model:** Gemini 3.8 Flash
- **AI Service:** Google Gemini API
- **IDE:** Visual Studio Code
- **Environment Configuration:** Python dotenv

## 3. Implementation

The application was developed using Python and Flask.

The Gemini API is used to analyze uploaded food images. The API key is configured through the `.env` file.

The application includes the following features:

- Food image upload
- Image format and size validation
- Food recognition using Gemini API
- Food name identification
- Visible ingredients identification
- Food category and cooking method
- Estimated portion size
- Confidence level and uncertainty notes
- Loading message during image processing
- Error handling for failed requests

## 4. User Flow

1. User opens the application.
2. User selects a food image.
3. The application validates the image.
4. The image is sent to the Flask backend.
5. Flask sends the image to the Gemini API.
6. Gemini analyzes the image.
7. The application displays the recognition result.

## 5. Result Information

The application displays the following information:

- Food Name
- Other Visible Food Items
- Food Category
- Cooking Method
- Visible Ingredients
- Estimated Portion Size
- Uncertainty Notes

## 6. Application Screenshot

The following screenshot shows the initial interface of the food recognition application, where users can select and upload a food image.

<img src="../research/evidence/scan-flow/home-page.jpg" width="500">

**Image Source:** iStock

## 7. Testing and Results

### Test 1: Food Image Recognition

**Purpose:** To check food identification using an uploaded food image.

<img src="../research/evidence/scan-flow/food-image-selected.jpg" width="500">

**Image Source:** iStock

**Result:** The application successfully identified the food image and displayed the food name and visible ingredients.

<img src="../research/evidence/scan-flow/food-recognition-result.jpg" width="500">

**Image Source:** iStock

### Test 2: Large Image Validation

**Purpose:** To check image size validation using a high-resolution image larger than 5 MB.

<img src="../research/evidence/scan-flow/large-image-validation.jpg" width="500">

**Image Source:** [Pexels - Food Photos](https://www.pexels.com/search/food/)

**Result:** The application rejected the image and displayed an error message.

### Test 3: No Food Image Detection

**Purpose:** To check the application with an image that does not contain food.

<img src="../research/evidence/scan-flow/no-food-detected.jpg" width="500">

**Image Source:** iStock

**Result:** The application displayed "No food detected".

### Test 4: Invalid API Key Handling

**Purpose:** To check error handling with an invalid Gemini API key.

<img src="../research/evidence/scan-flow/API-Error.jpg" width="500">

**Result:** The application displayed a service unavailable message.

### Test 5: Unsupported File Format

**Purpose:** To check the application with unsupported file formats such as PDF or TXT.

<img src="../research/evidence/scan-flow/unsupported-file-format.jpg" width="500">

**Result:** The application rejected the unsupported file and displayed an error message.

## 8. Nutrition Information

Exact calories and nutritional values cannot be confirmed from an image alone. Therefore, the application does not provide unverified exact nutrition information.



## 9. Current Limitations

- Similar-looking food items may be difficult to identify correctly.
- Recognition results may vary depending on image quality.
- Exact ingredient quantities and food weight cannot be confirmed from an image alone.
- Internet connection and a valid Gemini API key are required.
- **Camera Input:** The current prototype supports image upload only. Camera capture functionality has not been implemented yet and may be considered for future improvements.

## 10. Run Instructions

1. **Open Project:** Open the `Indian-food-recognition-platform` folder in Visual Studio Code.

2. **Configure API Key:** Create a `.env` file in the project root directory and add the following details:

   `GEMINI_API_KEY=your_gemini_api_key_here`

   `GEMINI_MODEL=gemini-3.8-flash`

3. **Open Terminal:** Open the VS Code terminal from the project root directory and install the required packages:

   `pip install -r requirements.txt`

4. **Run Application:** Execute the following command:

   `python src/app.py`

5. **Open in Browser:** After the Flask server starts, visit:

   `http://127.0.0.1:5000`

6. **Upload Image:** Select a food image, upload it, and wait for the AI-generated recognition result.

**Note:** A valid Gemini API key and an active internet connection are required. The `.env` file must not be committed to GitHub.
## 11. References

### Image Sources

- **iStock:** https://www.istockphoto.com/
- **Pexels - Food Photos:** https://www.pexels.com/search/food/
- **Pexels License:** https://www.pexels.com/license/

### Technical Documentation

- **Google Gemini API Documentation:** https://ai.google.dev/gemini-api/docs
- **Flask Documentation:** https://flask.palletsprojects.com/
- **Python Documentation:** https://docs.python.org/3/
- **Python dotenv Documentation:** https://pypi.org/project/python-dotenv/

### Project Evidence

All screenshots and testing evidence are available in:

`docs/research/evidence/scan-flow`

## 12. Expected Outcome

The initial food image input and result flow has been developed and tested. Users can upload a food image and receive AI-generated food information or a clear error message.
