import tkinter as tk
from tkinter import font as tkfont
from screens import WelcomeScreen, MetricsScreen, ExerciseScreen, BPMScreen, ResultScreen

class CardiacApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)

        self.title("Cardiac Health Advisor")
        self.geometry("800x600")
        self.resizable(False, False)

        # Shared data dictionary to store user metrics and results
        self.shared_data = {
            "age": tk.StringVar(),
            "gender": tk.StringVar(),
            "height": tk.StringVar(),
            "weight": tk.StringVar(),
            "bpm": tk.StringVar()
        }

        # Container for all frames
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Initialize all screens
        for F in (WelcomeScreen, MetricsScreen, ExerciseScreen, BPMScreen, ResultScreen):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("WelcomeScreen")

    def show_frame(self, page_name):
        '''Show a frame for the given page name'''
        frame = self.frames[page_name]
        frame.tkraise()
        # Optional: Call an 'on_show' method if the frame has one to refresh data
        if hasattr(frame, "on_show"):
            frame.on_show()
