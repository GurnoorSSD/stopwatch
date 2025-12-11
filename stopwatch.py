import tkinter as tk

class Stopwatch:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Stopwatch")
        self.running = False
        self.counter = 0  # time in seconds

        # Label to display time
        self.label = tk.Label(self.window, text="00:00:00", font=("Arial", 40))
        self.label.pack(pady=20)

        # Buttons
        self.start_button = tk.Button(self.window, text="Start", width=10, command=self.start)
        self.start_button.pack(side="left", padx=10, pady=10)

        self.stop_button = tk.Button(self.window, text="Stop", width=10, command=self.stop)
        self.stop_button.pack(side="left", padx=10, pady=10)

        self.reset_button = tk.Button(self.window, text="Reset", width=10, command=self.reset)
        self.reset_button.pack(side="left", padx=10, pady=10)

        self.update_timer()
        self.window.mainloop()

    def update_timer(self):
        if self.running:
            self.counter += 1
            self.display_time()
        self.window.after(1000, self.update_timer)  # update every 1 second

    def display_time(self):
        hrs = self.counter // 3600
        mins = (self.counter % 3600) // 60
        secs = self.counter % 60
        self.label.config(text=f"{hrs:02d}:{mins:02d}:{secs:02d}")

    def start(self):
        self.running = True

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.counter = 0
        self.display_time()

Stopwatch()
