import tkinter as tk
from tkinter import messagebox
import time
from logic import get_health_advice

class BaseScreen(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.configure(bg="#f0f0f0") # Light gray background

    def add_header(self, text):
        label = tk.Label(self, text=text, font=("Helvetica", 24, "bold"), bg="#f0f0f0", fg="#333")
        label.pack(pady=20)
    
    def add_text(self, text, size=12):
        label = tk.Label(self, text=text, font=("Helvetica", size), bg="#f0f0f0", fg="#555", wraplength=700, justify="center")
        label.pack(pady=10)

    def add_button(self, text, command, color="#4CAF50"):
        btn = tk.Button(self, text=text, command=command, font=("Helvetica", 14, "bold"), bg=color, fg="white", padx=20, pady=10, borderwidth=0)
        btn.pack(pady=20)

class WelcomeScreen(BaseScreen):
    def __init__(self, parent, controller):
        BaseScreen.__init__(self, parent, controller)
        self.add_header("Cardiac Health Advisor")
        
        explanation = (
            "Welcome to the Cardiac Health Advisor.\n\n"
            "This application will help you assess your cardiac health through a simple exercise test.\n\n"
            "The Process:\n"
            "1. Enter your basic body metrics.\n"
            "2. Perform a 30-second exercise (Jumping Jacks or Squats).\n"
            "3. Measure your heart rate immediately after.\n"
            "4. Receive personalized advice based on your recovery."
        )
        self.add_text(explanation, size=14)
        self.add_button("Start Now", lambda: controller.show_frame("MetricsScreen"))

class MetricsScreen(BaseScreen):
    def __init__(self, parent, controller):
        BaseScreen.__init__(self, parent, controller)
        self.add_header("Enter Your Metrics")

        form_frame = tk.Frame(self, bg="#f0f0f0")
        form_frame.pack(pady=20)

        def create_entry(label_text, var):
            row = tk.Frame(form_frame, bg="#f0f0f0")
            row.pack(fill="x", pady=5)
            lbl = tk.Label(row, text=label_text, width=15, anchor="e", bg="#f0f0f0", font=("Helvetica", 12))
            lbl.pack(side="left", padx=10)
            entry = tk.Entry(row, textvariable=var, font=("Helvetica", 12))
            entry.pack(side="left", padx=10)

        create_entry("Age:", controller.shared_data["age"])
        create_entry("Height (cm):", controller.shared_data["height"])
        create_entry("Weight (kg):", controller.shared_data["weight"])
        
        # Gender Radio Buttons
        row = tk.Frame(form_frame, bg="#f0f0f0")
        row.pack(fill="x", pady=5)
        lbl = tk.Label(row, text="Sex:", width=15, anchor="e", bg="#f0f0f0", font=("Helvetica", 12))
        lbl.pack(side="left", padx=10)
        tk.Radiobutton(row, text="Male", variable=controller.shared_data["gender"], value="Male", bg="#f0f0f0", font=("Helvetica", 12)).pack(side="left")
        tk.Radiobutton(row, text="Female", variable=controller.shared_data["gender"], value="Female", bg="#f0f0f0", font=("Helvetica", 12)).pack(side="left")
        controller.shared_data["gender"].set("Male") # Default

        self.add_button("Next", self.validate_and_proceed)

    def validate_and_proceed(self):
        try:
            age = int(self.controller.shared_data["age"].get())
            height = float(self.controller.shared_data["height"].get())
            weight = float(self.controller.shared_data["weight"].get())
            if age <= 0 or height <= 0 or weight <= 0:
                raise ValueError
            self.controller.show_frame("ExerciseScreen")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid positive numbers for Age, Height, and Weight.")

class ExerciseScreen(BaseScreen):
    def __init__(self, parent, controller):
        BaseScreen.__init__(self, parent, controller)
        self.add_header("Exercise Test")
        
        self.instr_label = tk.Label(self, text="Get ready to perform Jumping Jacks or Squats for 30 seconds.", font=("Helvetica", 14), bg="#f0f0f0", wraplength=700)
        self.instr_label.pack(pady=20)

        self.timer_label = tk.Label(self, text="30", font=("Helvetica", 72, "bold"), bg="#f0f0f0", fg="#d32f2f")
        self.timer_label.pack(pady=30)
        
        self.start_btn = tk.Button(self, text="Start Test Now", command=self.start_timer, font=("Helvetica", 16, "bold"), bg="#4CAF50", fg="white", padx=30, pady=15)
        self.start_btn.pack(pady=20)
        
        self.next_btn = tk.Button(self, text="I'm Done - Measure BPM", command=lambda: controller.show_frame("BPMScreen"), font=("Helvetica", 14), bg="#2196F3", fg="white", state="disabled")
        self.next_btn.pack(pady=10)

    def start_timer(self):
        self.start_btn.config(state="disabled")
        self.remaining = 30
        self.update_timer()

    def update_timer(self):
        if self.remaining >= 0:
            self.timer_label.config(text=str(self.remaining))
            self.remaining -= 1
            self.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="DONE!")
            self.instr_label.config(text="Stop exercising! Immediately take your pulse.")
            self.next_btn.config(state="normal")

class BPMScreen(BaseScreen):
    def __init__(self, parent, controller):
        BaseScreen.__init__(self, parent, controller)
        self.add_header("Measure Heart Rate")
        
        instructions = (
            "How to measure your BPM:\n\n"
            "1. Place your index and middle fingers on your neck (carotid artery) or wrist (radial artery).\n"
            "2. Count the beats for 15 seconds.\n"
            "3. Multiply by 4 to get your Beats Per Minute (BPM).\n"
            "   (e.g., 20 beats in 15s -> 80 BPM)"
        )
        self.add_text(instructions, size=14)

        input_frame = tk.Frame(self, bg="#f0f0f0")
        input_frame.pack(pady=20)
        
        tk.Label(input_frame, text="Enter BPM:", font=("Helvetica", 14), bg="#f0f0f0").pack(side="left", padx=10)
        tk.Entry(input_frame, textvariable=controller.shared_data["bpm"], font=("Helvetica", 14), width=10).pack(side="left")

        self.add_button("Get Advice", self.show_results)

    def show_results(self):
        try:
            bpm = int(self.controller.shared_data["bpm"].get())
            if bpm <= 0 or bpm > 250:
                raise ValueError
            self.controller.show_frame("ResultScreen")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid Heart Rate (BPM).")

class ResultScreen(BaseScreen):
    def __init__(self, parent, controller):
        BaseScreen.__init__(self, parent, controller)
        self.add_header("Your Health Advice")
        
        self.result_text = tk.Label(self, text="", font=("Helvetica", 14), bg="#f0f0f0", justify="left", wraplength=700)
        self.result_text.pack(pady=20)
        
        self.add_button("Restart", lambda: controller.show_frame("WelcomeScreen"), color="#2196F3")

    def on_show(self):
        age = self.controller.shared_data["age"].get()
        bpm = self.controller.shared_data["bpm"].get()
        advice = get_health_advice(age, bpm)
        self.result_text.config(text=advice)
