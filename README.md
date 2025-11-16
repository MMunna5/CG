# ✨ Side-by-Side Image Enhancement App

A real-time image enhancement web application built with Streamlit that allows users to adjust brightness, contrast, saturation, and gamma correction with instant side-by-side preview.

## Features

- **Real-time Image Enhancement**: See changes instantly as you adjust sliders
- **Side-by-Side Comparison**: View original and enhanced images simultaneously
- **Multiple Adjustment Controls**:
  - Gamma correction (0.1 - 3.0)
  - Brightness adjustment (0.5 - 3.0)
  - Contrast control (0.5 - 3.0)
  - Saturation tuning (0.0 - 3.0)
- **Image Download**: Save your enhanced images as PNG files
- **Support for Multiple Formats**: JPG, JPEG, and PNG files

## Technologies Used

- **Streamlit**: Web application framework
- **OpenCV (cv2)**: Image processing operations
- **PIL (Pillow)**: Image loading and conversion
- **NumPy**: Numerical operations on image arrays

## Installation

1. Clone or download this repository

2. Install the required dependencies:

```bash
pip install streamlit opencv-python pillow numpy
```

## Usage

1. Run the Streamlit application:

```bash
streamlit run main.py
```

2. Open your web browser (Streamlit will automatically open it or provide a local URL, typically http://localhost:8501)

3. Upload an image using the file uploader (JPG, JPEG, or PNG format)

4. Use the sidebar sliders to adjust:
   - **Gamma**: Controls overall brightness using gamma correction
   - **Brightness**: Adjusts the brightness level
   - **Contrast**: Modifies the contrast intensity
   - **Saturation**: Changes color saturation

5. View the original and enhanced images side by side

6. Click the "Download Enhanced Image" button to save your edited image

## How It Works

The application processes images through the following pipeline:

1. **Gamma Correction**: Applies non-linear brightness adjustment using lookup tables
2. **HSV Color Space Conversion**: Converts image to HSV for better saturation and brightness control
3. **Saturation Adjustment**: Modifies the S channel in HSV space
4. **Brightness & Contrast**: Adjusts the V channel with scaling and offset
5. **Color Space Conversion**: Converts back to RGB for display

## Project Structure

```
CG/
├── main.py       # Main Streamlit application
└── README.md     # Project documentation
```

## Requirements

- Python 3.7+
- streamlit
- opencv-python
- pillow
- numpy

## License

This project is open source and available for educational and personal use.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Acknowledgments

Built with Streamlit, OpenCV, and Python for intuitive image enhancement.
