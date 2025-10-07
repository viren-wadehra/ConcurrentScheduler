import tkinter as tk
from tkinter import ttk, messagebox

class SchedulerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Concurrent Job Scheduler")
        self.root.geometry("800x600")
        self.root.configure(bg="#f7f7f7")

        # Style MUST be after tk.Tk() creation
        style = ttk.Style(self.root)
        style.theme_use('clam')

        # Input Frame
        input_frame = ttk.Frame(self.root)
        input_frame.pack(pady=15, fill="x", padx=30)

        ttk.Label(input_frame, text="Burst Time:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.burst_entry = ttk.Entry(input_frame, width=12)
        self.burst_entry.grid(row=0, column=1, padx=6, pady=5, sticky="w")

        ttk.Label(input_frame, text="Priority:").grid(row=0, column=2, padx=10, pady=5, sticky="e")
        self.priority_entry = ttk.Entry(input_frame, width=12)
        self.priority_entry.grid(row=0, column=3, padx=6, pady=5, sticky="w")

        add_btn = ttk.Button(input_frame, text="Add Job", command=self.add_job)
        add_btn.grid(row=0, column=4, padx=18, pady=5, sticky="w")

        # Table Frame
        table_frame = ttk.Frame(self.root)
        table_frame.pack(pady=10, fill="x", padx=30)
        self.tree = ttk.Treeview(table_frame, columns=("Burst", "Priority"), show="headings", height=7)
        self.tree.heading("Burst", text="Burst Time")
        self.tree.heading("Priority", text="Priority")
        self.tree.column("Burst", anchor="center", width=100)
        self.tree.column("Priority", anchor="center", width=100)
        self.tree.pack(fill="x")

        # Options Frame
        options_frame = ttk.Frame(self.root)
        options_frame.pack(pady=10, fill="x", padx=30)

        ttk.Label(options_frame, text="Policy:").grid(row=0, column=0, padx=5, sticky="e")
        self.policy_var = tk.StringVar(value="fifo")
        self.policy_box = ttk.Combobox(options_frame, textvariable=self.policy_var,
                                       values=["fifo", "priority", "sjf"], width=12, state="readonly")
        self.policy_box.grid(row=0, column=1, padx=5, sticky="w")

        ttk.Label(options_frame, text="Workers:").grid(row=0, column=2, padx=12, sticky="e")
        self.worker_spin = ttk.Spinbox(options_frame, from_=1, to=10, width=6)
        self.worker_spin.grid(row=0, column=3, padx=5, sticky="w")

        start_btn = ttk.Button(self.root, text="Start Scheduler", command=self.start_scheduler)
        start_btn.pack(pady=16)

        # Log Frame
        log_frame = ttk.Frame(self.root)
        log_frame.pack(pady=4, fill="both", expand=True, padx=18)
        ttk.Label(log_frame, text="Scheduler Log:").pack(anchor="w")
        self.log = tk.Text(log_frame, height=10, width=92, state="disabled", bg="#ffffff", fg="#333344", font=("Consolas", 10))
        self.log.pack(fill="both", expand=True, pady=6)

        self.jobs = []
        self.job_counter = 1

    def add_job(self):
        try:
            burst = int(self.burst_entry.get())
            priority = int(self.priority_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Burst time and Priority must be integers")
            return

        self.tree.insert("", "end", values=(burst, priority))
        self.job_counter += 1
        self.burst_entry.delete(0, tk.END)
        self.priority_entry.delete(0, tk.END)

    def start_scheduler(self):
        messagebox.showinfo("Start", "Scheduler started!")  # For demonstration

if __name__ == "__main__":
    root = tk.Tk()
    app = SchedulerUI(root)
    root.mainloop()
