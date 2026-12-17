# SVL-03 - Initial Food Image Input and Result Flow

## 1. Objective
 
The objective of this task was to develop an initial food image input and recognition flow for the Indian Food Recognition application.

The application allows users to upload food images and receive AI-generated food information.

## 2. Technology Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **AI Model:** Gemini 3.8 Flash
- **AI Service:** Google Gemini API
- **IDE:** Visual Studio Code
- **Environment Configuration:** Python dotenv

## 3. Implementation

The application was developed using Python and Flask.

The Gemini API was integrated using a Gemini API key configured through the `.env` file.

The following features were implemented:

- Food image upload
- Image format and size validation
- Food recognition using Gemini 3.8 Flash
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

The application can display:

- Food name
- Other visible food items
- Food category
- Cooking method
- Visible ingredients
- Estimated portion size
- Confidence level
- Uncertainty notes

## 6. Testing and Results

### Test 1: Food Image Recognition

**Purpose:** To check food identification using an uploaded image.

**Result:** Food name and visible ingredients were displayed.

**Screenshot:**

<!-- Add food recognition screenshot here -->

### Test 2: Large Image Validation

**Purpose:** To check image size validation.

**Result:** An error was displayed for an image larger than 5 MB.

**Screenshot:**

<!-- Add large image screenshot here -->

### Test 3: No Food Image Detection

**Purpose:** To check the application with an image containing no food.

**Result:** The application displayed "No food detected".

**Screenshot:**

<!-- Add no-food screenshot here -->

### Test 4: Invalid API Key Handling

**Purpose:** To check the application using an invalid Gemini API key.

**Result:** The application displayed a service unavailable error message.

**Screenshot:**

<!-- Add API error screenshot here -->

### Test 5: Unsupported File Format

**Purpose:** To check unsupported file formats.

**Result:** An error was displayed for the unsupported file format.

**Screenshot:**

<!-- Add unsupported file screenshot here -->

## 7. Nutrition Information

Exact calories and nutritional values cannot be confirmed from an image alone.

Nutrition estimates should only be provided when reliable food and serving information is available.

## 8. Current Limitations

- Similar-looking dishes may be identified incorrectly.
- Poor image quality can affect recognition.
- Exact ingredients and portion weight cannot always be identified.
- Gemini API requires an internet connection and a valid API key.
- Camera input depends on browser and device support.
- AI-generated results may not always be accurate.

## 9. Run Instructions

1. Open the project in Visual Studio Code.
2. Install the required Python packages.
3. Create a `.env` file in the project root.
4. Add the Gemini API key and model configuration.
5. Run the application:

   `python docs/research/src/app.py`

6. Open `http://127.0.0.1:5000` in a browser.

**Note:** The `.env` file contains the API key and should not be uploaded to GitHub.

## 10. Expected Outcome

The initial food image recognition flow was developed and tested.

Users can upload food images and receive AI-generated food information or a clear error message.
