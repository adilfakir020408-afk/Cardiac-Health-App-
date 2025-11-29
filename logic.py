def calculate_max_heart_rate(age):
    """Calculates the estimated maximum heart rate based on age."""
    try:
        return 220 - int(age)
    except ValueError:
        return 0

def get_health_advice(age, bpm):
    """
    Provides health advice based on age and heart rate after exercise.
    Assumes the heart rate was taken after a 30-second moderate exercise.
    """
    try:
        age = int(age)
        bpm = int(bpm)
    except ValueError:
        return "Invalid input provided."

    max_hr = calculate_max_heart_rate(age)
    if max_hr <= 0:
        return "Invalid age provided."

    # Calculate percentage of max heart rate
    intensity = (bpm / max_hr) * 100

    advice = f"Your estimated Max Heart Rate is {max_hr} BPM.\n"
    advice += f"Your measured Heart Rate is {bpm} BPM ({intensity:.1f}% of max).\n\n"

    if intensity < 40:
        advice += "Result: Low Intensity.\n"
        advice += "Your heart rate remained quite low. If you felt you were exercising hard, this could indicate excellent fitness (athlete level) or that the measurement might be incorrect."
    elif 40 <= intensity < 60:
        advice += "Result: Moderate Recovery.\n"
        advice += "Your heart rate rose to a moderate level. This is a typical response for light to moderate exercise. Your heart seems to be responding normally."
    elif 60 <= intensity < 80:
        advice += "Result: Vigorous Response.\n"
        advice += "Your heart rate got into the vigorous zone. This is good for cardiovascular conditioning! Ensure you cool down properly."
    else: # >= 80
        advice += "Result: High Intensity.\n"
        advice += "Your heart rate is quite high (near your maximum). If you are not a regular exerciser, please be careful and consult a doctor before undertaking strenuous activity. If you pushed very hard, this is expected."

    return advice
