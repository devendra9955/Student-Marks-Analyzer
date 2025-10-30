import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

def analyze_marks():
    try:
        marks = [
            float(entry_adbms.get()),
            float(entry_python.get()),
            float(entry_math.get()),
            float(entry_daa.get()),
            float(entry_cpp.get())
        ]
        
        subjects = ['ADBMS', 'PYTHON', 'MATH', 'DAA', 'C++']
        avg = np.mean(marks)
        highest = np.max(marks)
        lowest = np.min(marks)
        std_dev = np.std(marks)

        result = (f"Average Marks: {avg:.2f}\n"
                  f"Highest Marks: {highest}\n"
                  f"Lowest Marks: {lowest}\n"
                  f"Standard Deviation: {std_dev:.2f}")
        messagebox.showinfo("Result", result)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle("Student Marks Visualization", fontsize=14, fontweight='bold')

        axes[0].bar(subjects, marks, color='skyblue', edgecolor='black')
        axes[0].set_title("Subject-wise Marks", fontsize=12)
        axes[0].set_xlabel("Subjects")
        axes[0].set_ylabel("Marks")
        axes[0].set_ylim(0, 100)
        axes[0].axhline(avg, color='red', linestyle='--', label=f'Average ({avg:.2f})')
        axes[0].legend()

   
        def custom_autopct(pct):
            if all(m == 100 for m in marks):
                return "100%"
            else:
                return f"{pct:.1f}%"

        axes[1].pie(marks, labels=subjects, autopct=custom_autopct, startangle=140,
                    colors=plt.cm.Paired(np.arange(len(subjects))))
        axes[1].set_title("Percentage Distribution")

        plt.tight_layout(rect=[0, 0, 1, 0.95])
        plt.show()

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric marks!")

root = tk.Tk()
root.title("Student Marks Analyzer")
root.geometry("400x480")
root.config(bg="#e6f0ff")

title = tk.Label(root, text="Student Marks Analyzer", font=("Arial", 18, "bold"), bg="#e6f0ff", fg="#003366")
title.pack(pady=10)

tk.Label(root, text="ADBMS:", bg="#e6f0ff", font=("Arial", 12)).pack()
entry_adbms = tk.Entry(root)
entry_adbms.pack()

tk.Label(root, text="PYTHON:", bg="#e6f0ff", font=("Arial", 12)).pack()
entry_python = tk.Entry(root)
entry_python.pack()

tk.Label(root, text="MATH:", bg="#e6f0ff", font=("Arial", 12)).pack()
entry_math = tk.Entry(root)
entry_math.pack()

tk.Label(root, text="DAA:", bg="#e6f0ff", font=("Arial", 12)).pack()
entry_daa = tk.Entry(root)
entry_daa.pack()

tk.Label(root, text="C++:", bg="#e6f0ff", font=("Arial", 12)).pack()
entry_cpp = tk.Entry(root)
entry_cpp.pack()

btn_analyze = tk.Button(root, text="Analyze Marks", bg="#4da6ff", fg="white",
                        font=("Arial", 12, "bold"), command=analyze_marks)
btn_analyze.pack(pady=20)

root.mainloop()
