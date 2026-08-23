import tkinter as tk
from tkinter import messagebox
import os
import csv
from datetime import datetime
import matplotlib.pyplot as plt

DATA_FILE = "health_records.csv"

# ---------- 1. HEALTH‑RISK ASSESSMENT ----------
def assess_health(bp, sugar, chol, weight, height):
    risks, tips, doctor = [], [], []
    bmi = weight / ((height / 100) ** 2)

    # BMI
    if bmi > 25:
        risks.append("Overweight")
        tips.append("Exercise daily, eat a balanced diet")
        doctor.append("Dietician / Endocrinologist")
    elif bmi < 18.5:
        risks.append("Underweight")
        tips.append("Increase calorie intake, check metabolism")
        doctor.append("Dietician")

    # Blood Pressure
    if bp > 140:
        risks.append("High Blood Pressure")
        tips.append("Reduce salt, manage stress")
        doctor.append("Cardiologist")
    elif bp < 90:
        risks.append("Low Blood Pressure")
        tips.append("Increase fluids and salt intake")
        doctor.append("General Physician")

    # Sugar
    if sugar > 140:
        risks.append("High Blood Sugar")
        tips.append("Limit sugary food, exercise regularly")
        doctor.append("Endocrinologist")
    elif sugar < 70:
        risks.append("Low Blood Sugar")
        tips.append("Eat small, frequent meals")
        doctor.append("General Physician")

    # Cholesterol
    if chol > 200:
        risks.append("High Cholesterol")
        tips.append("Avoid fried food, eat more fiber")
        doctor.append("Cardiologist")

    return risks, tips, list(set(doctor))


# ---------- 2. FILE‑HANDLING UTILITIES ----------
def save_record(bp, sugar, chol, weight, height):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DATA_FILE, "a", newline="") as f:
        csv.writer(f).writerow([now, bp, sugar, chol, weight, height])


def clear_records():  # ← NEW FUNCTION
    if not os.path.exists(DATA_FILE):
        messagebox.showinfo("Info", "No record file exists yet.")
        return
    if messagebox.askyesno("Confirm", "Delete ALL saved records?"):
        open(DATA_FILE, "w").close()          # truncate file
        messagebox.showinfo("Done", "All records cleared.")


# ---------- 3. PLOTTING ----------
def compare_and_plot():
    if not os.path.exists(DATA_FILE):
        messagebox.showinfo("Error", "No data available to compare.")
        return

    with open(DATA_FILE, newline="") as f:
        rows = list(csv.reader(f))
    if len(rows) < 2:
        messagebox.showinfo("Note", "Need at least 2 records to compare.")
        return

    prev = list(map(float, rows[-2][1:]))
    curr = list(map(float, rows[-1][1:]))
    labels = ["BP", "Sugar", "Chol", "Weight", "Height"]

    plt.figure(figsize=(8, 5))
    plt.plot(labels, prev, marker="o", label="Previous")
    plt.plot(labels, curr, marker="o", label="Current")
    plt.title("Health Comparison")
    plt.xlabel("Parameters")
    plt.ylabel("Values")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# ---------- 4. GUI ----------
root = tk.Tk()
root.title("Health Risk Monitor")
root.geometry("400x540")
root.config(bg="#f0f8ff")

tk.Label(root, text="Enter Your Health Details",
         font=("Arial", 16, "bold"), bg="#f0f8ff").pack(pady=10)


def make_entry(label):
    tk.Label(root, text=label, font=("Arial", 12), bg="#f0f8ff").pack()
    e = tk.Entry(root, font=("Arial", 12))
    e.pack(pady=4)
    return e


entry_bp = make_entry("Blood Pressure (mmHg)")
entry_sugar = make_entry("Sugar Level (mg/dL)")
entry_chol = make_entry("Cholesterol (mg/dL)")
entry_weight = make_entry("Weight (kg)")
entry_height = make_entry("Height (cm)")


def submit():
    try:
        bp = float(entry_bp.get())
        sugar = float(entry_sugar.get())
        chol = float(entry_chol.get())
        weight = float(entry_weight.get())
        height = float(entry_height.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
        return

    save_record(bp, sugar, chol, weight, height)
    risks, tips, doctors = assess_health(bp, sugar, chol, weight, height)

    out = ["🔍 Possible Risks:"]
    out += [f"• {r}" for r in risks] or ["• None"]
    out += ["", "💡 Tips:"]
    out += [f"• {t}" for t in tips] or ["• Maintain your health"]
    out += ["", "👨‍⚕️ Consult:"]
    out += [f"• {d}" for d in doctors] or ["• No consultation needed now"]

    messagebox.showinfo("Health Analysis", "\n".join(out))


tk.Button(root, text="Submit",
          font=("Arial", 12, "bold"), bg="#87cefa", command=submit).pack(pady=10)
tk.Button(root, text="Compare Records",
          font=("Arial", 12, "bold"), bg="#ffa07a", command=compare_and_plot).pack(pady=5)
tk.Button(root, text="Clear Records",            # ← NEW BUTTON
          font=("Arial", 12, "bold"), bg="#ff6347", command=clear_records).pack(pady=5)

root.mainloop()
