# Cardiac Health Advisor

A desktop application designed to help users assess their cardiac health through a simple, guided exercise test.

## Overview

The Cardiac Health Advisor guides you through a standard process to measure your heart rate recovery after exercise. By comparing your heart rate after a 30-second bout of moderate exercise (Jumping Jacks or Squats) against your estimated maximum heart rate, the app provides personalized feedback on your cardiovascular response.

## Features

*   **User Metrics Input**: Collects Age, Height, Weight, and Sex to calculate health baselines.
*   **Guided Exercise Test**: A built-in 30-second timer for performing Jumping Jacks or Squats.
*   **Heart Rate Analysis**: Calculates exercise intensity percentage based on your estimated Max Heart Rate (220 - Age).
*   **Instant Feedback**: Provides immediate advice categorized by intensity zones (Low, Moderate, Vigorous, High).

## Prerequisites

*   **Python 3.x**: Ensure you have Python installed on your system.
*   **Tkinter**: This usually comes pre-installed with Python on Windows and macOS.
    *   *Linux users might need to install it separately (e.g., `sudo apt-get install python3-tk`).*

## Installation

1.  Clone or download this repository to your local machine.
2.  Navigate to the project directory:
    ```bash
    cd cardiac_health_app
    ```

## Usage

Run the application using Python:

```bash
python main.py
```

### How to Use

1.  **Welcome Screen**: Click "Start Now".
2.  **Enter Metrics**: Input your Age, Height, Weight, and Sex. Click "Next".
3.  **Exercise**:
    *   Prepare to do Jumping Jacks or Squats.
    *   Click "Start Test Now".
    *   Exercise until the 30-second timer hits zero.
4.  **Measure BPM**:
    *   Immediately find your pulse (neck or wrist).
    *   Count beats for 15 seconds and multiply by 4 (or count for 60s).
    *   Enter the value in the "Enter BPM" field.
5.  **Get Results**: Read your personalized health advice.

## Project Structure

*   `main.py`: Entry point of the application.
*   `app.py`: Main application class and window setup.
*   `screens.py`: UI definitions for all application screens.
*   `logic.py`: Health calculation logic and advice generation.

## Disclaimer

**This application is for informational purposes only and is NOT a medical device.**
The advice provided is based on general formulas and should not replace professional medical consultation. If you experience chest pain, dizziness, or shortness of breath, stop exercising immediately and consult a doctor.
