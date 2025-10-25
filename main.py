import tkinter as tk
import re

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "111111",
    "1234567890", "1234567", "password1", "iloveyou", "admin", "Incorrectpassword", "Tryagain",
}

BG_COLOR = "#ADD8E6"   # light blue
ENTRY_BG = "#FFFF88"   # light yellow

def score_password(pwd: str):
    # default criteria (all False) so function always returns three values
    criteria = {
        "length8": False,
        "length12": False,
        "lower": False,
        "upper": False,
        "digit": False,
        "special": False,
        "no_space": False,
        "not_common": False
    }

    if not pwd:
        percent = 0
        verdict = "Too short"
        return percent, verdict, criteria

    criteria.update({
        "length8": len(pwd) >= 8,
        "length12": len(pwd) >= 12,
        "lower": bool(re.search(r"[a-z]", pwd)),
        "upper": bool(re.search(r"[A-Z]", pwd)),
        "digit": bool(re.search(r"\d", pwd)),
        "special": bool(re.search(r"[^A-Za-z0-9]", pwd)),
        "no_space": not bool(re.search(r"\s", pwd)),
        "not_common": pwd.lower() not in COMMON_PASSWORDS
    })

    score = 0
    score += 2 if criteria["length8"] else 0
    score += 1 if criteria["length12"] else 0
    score += 1 if criteria["lower"] else 0
    score += 1 if criteria["upper"] else 0
    score += 1 if criteria["digit"] else 0
    score += 1 if criteria["special"] else 0
    score += 1 if criteria["no_space"] else 0
    score += 1 if criteria["not_common"] else 0

    max_score = 8
    percent = int(score / max_score * 100)

    if percent < 30:
        verdict = "Very Weak"
    elif percent < 50:
        verdict = "Weak"
    elif percent < 70:
        verdict = "Moderate"
    elif percent < 90:
        verdict = "Strong"
    else:
        verdict = "Very Strong"

    return percent, verdict, criteria

def update_display(event=None):
    pwd = entry.get()
    percent, verdict, crit = score_password(pwd)

    # Update progress bar
    canvas.delete("bar")
    width = int(bar_width * percent / 100)
    color = "#e74c3c" if percent < 40 else "#f39c12" if percent < 70 else "#2ecc71"
    if width > 0:
        canvas.create_rectangle(0, 0, width, bar_height, fill=color, width=0, tags="bar")
    canvas.create_rectangle(0, 0, bar_width, bar_height, outline="#444", width=1)

    label_verdict.config(text=f"{verdict} ({percent}%)")

    crit_texts = [
        ("At least 8 characters", crit["length8"]),
        ("At least 12 characters (bonus)", crit["length12"]),
        ("Has lowercase", crit["lower"]),
        ("Has uppercase", crit["upper"]),
        ("Has digit", crit["digit"]),
        ("Has special character", crit["special"]),
        ("No spaces", crit["no_space"]),
        ("Not a common password", crit["not_common"]),
    ]
    for lbl, (text, passed) in zip(criteria_labels, crit_texts):
        lbl.config(text=("✔ " if passed else "✖ ") + text, fg="#116611" if passed else "#cc0000")

def toggle_show():
    entry.config(show="" if show_var.get() else "*")

root = tk.Tk()
root.title("Password Strength Tester")
root.configure(bg=BG_COLOR)
root.resizable(False, False)
root.geometry("460x320")

tk.Label(root, text="Enter password:", bg=BG_COLOR, fg="black", font=("Segoe UI", 11)).pack(padx=10, pady=(12, 4), anchor="w")

entry = tk.Entry(root, bg=ENTRY_BG, fg="black", font=("Segoe UI", 12), width=36, show="*")
entry.pack(padx=10, pady=(0, 8), anchor="w")
entry.bind("<KeyRelease>", update_display)

show_var = tk.BooleanVar(value=False)
show_cb = tk.Checkbutton(root, text="Show password", bg=BG_COLOR, variable=show_var, command=toggle_show)
show_cb.pack(padx=10, anchor="w")

label_verdict = tk.Label(root, text=" ", bg=BG_COLOR, fg="black", font=("Segoe UI", 11, "bold"))
label_verdict.pack(padx=10, pady=(8, 6), anchor="w")

bar_width = 420
bar_height = 20
canvas = tk.Canvas(root, width=bar_width, height=bar_height, bg="#ffffff", highlightthickness=0)
canvas.pack(padx=10, anchor="w")

criteria_frame = tk.Frame(root, bg=BG_COLOR)
criteria_frame.pack(padx=10, pady=(10, 6), anchor="w")

criteria_labels = []
for i in range(8):
    lbl = tk.Label(criteria_frame, text="", bg=BG_COLOR, fg="black", font=("Segoe UI", 10))
    lbl.grid(row=i//2, column=i%2, sticky="w", padx=6, pady=2)
    criteria_labels.append(lbl)

update_display()
root.mainloop()
