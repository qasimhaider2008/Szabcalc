import tkinter as tk
from tkinter import ttk, messagebox

grade_points = {
    "A+": 4.0, "A":  4.0, "A-": 3.7,
    "B+": 3.3, "B":  3.0, "B-": 2.7,
    "C+": 2.3, "C":  2.0, "C-": 1.7,
    "D":  1.0,
    "F":  0.0,
}

grade_options = list(grade_points.keys())

default_courses = [
    "OOP Theory",
    "OOP Lab",
    "DLD Theory",
    "DLD Lab",
    "Islamiat / Humanities",
    "Pakistan Studies",
    "Statistics",
    "Holy Quran",
    "CPS",
]

rows = []

window = tk.Tk()
window.title("SzabCalc")
window.geometry("540x720")
window.resizable(False, False)
window.configure(bg="#F5F4F0")

title_font   = ("Segoe UI", 16, "bold")
label_font   = ("Segoe UI", 10)
header_font  = ("Segoe UI", 9, "bold")
entry_font   = ("Segoe UI", 10)
result_font  = ("Segoe UI", 22, "bold")
button_font  = ("Segoe UI", 10, "bold")

background   = "#F5F4F0"
card_bg      = "#FFFFFF"
accent       = "#3B6D11"
accent_dark  = "#27500A"
muted        = "#888780"
border       = "#D3D1C7"
row_alt      = "#FAFAF8"

header_frame = tk.Frame(window, bg=background, pady=16)
header_frame.pack(fill="x", padx=24)

tk.Label(header_frame, text="SzabCalc",
         font=title_font, bg=background, fg="#2C2C2A").pack(anchor="w")
tk.Label(header_frame, text="Enter your courses, grades, and credit hours",
         font=label_font, bg=background, fg=muted).pack(anchor="w")

table_card = tk.Frame(window, bg=card_bg, bd=0,
                      highlightbackground=border, highlightthickness=1)
table_card.pack(fill="x", padx=24, pady=(0, 12))

column_headers = tk.Frame(table_card, bg=background)
column_headers.pack(fill="x", padx=12, pady=(10, 4))

tk.Label(column_headers, text="COURSE NAME", font=header_font,
         bg=background, fg=muted, width=22, anchor="w").grid(row=0, column=0, padx=(0, 8))
tk.Label(column_headers, text="GRADE", font=header_font,
         bg=background, fg=muted, width=8, anchor="w").grid(row=0, column=1, padx=(0, 8))
tk.Label(column_headers, text="CREDITS", font=header_font,
         bg=background, fg=muted, width=7, anchor="w").grid(row=0, column=2)

rows_container = tk.Frame(table_card, bg=card_bg)
rows_container.pack(fill="x", padx=12, pady=(0, 10))

def add_row(name="", grade="A", credits="3"):
    index = len(rows)
    row_color = card_bg if index % 2 == 0 else row_alt

    row_frame = tk.Frame(rows_container, bg=row_color)
    row_frame.pack(fill="x", pady=2)

    course_name    = tk.StringVar(value=name)
    course_grade   = tk.StringVar(value=grade)
    course_credits = tk.StringVar(value=credits)

    course_entry = tk.Entry(row_frame, textvariable=course_name, font=entry_font,
                            bg=row_color, relief="flat", bd=0,
                            highlightbackground=border, highlightthickness=1,
                            width=22)
    course_entry.grid(row=0, column=0, padx=(0, 8), ipady=5)

    grade_dropdown = ttk.Combobox(row_frame, textvariable=course_grade,
                                  values=grade_options, font=entry_font,
                                  width=7, state="readonly")
    grade_dropdown.grid(row=0, column=1, padx=(0, 8))

    credits_entry = tk.Entry(row_frame, textvariable=course_credits, font=entry_font,
                             bg=row_color, relief="flat", bd=0,
                             highlightbackground=border, highlightthickness=1,
                             width=7, justify="center")
    credits_entry.grid(row=0, column=2, padx=(0, 8), ipady=5)

    def remove_row():
        rows.remove((course_name, course_grade, course_credits, row_frame))
        row_frame.destroy()

    tk.Button(row_frame, text="✕", font=("Segoe UI", 9), bg=row_color,
              fg=muted, relief="flat", bd=0, cursor="hand2",
              command=remove_row).grid(row=0, column=3)

    rows.append((course_name, course_grade, course_credits, row_frame))

for course in default_courses:
    add_row(course, "A", "3")

def reset_all():
    for course_name, course_grade, course_credits, row_frame in rows[:]:
        row_frame.destroy()
    rows.clear()
    for course in default_courses:
        add_row(course, "A", "3")
    gpa_result_label.config(text="—")
    grade_badge.config(text="")

buttons_frame = tk.Frame(window, bg=background)
buttons_frame.pack(fill="x", padx=24, pady=(0, 12))

tk.Button(buttons_frame, text="+ Add Course", font=button_font,
          bg=card_bg, fg=accent, relief="flat", bd=0, cursor="hand2",
          highlightbackground=border, highlightthickness=1,
          padx=14, pady=6,
          command=add_row).pack(side="left", padx=(0, 8))

tk.Button(buttons_frame, text="↺  Reset", font=button_font,
          bg=card_bg, fg=muted, relief="flat", bd=0, cursor="hand2",
          highlightbackground=border, highlightthickness=1,
          padx=14, pady=6,
          command=reset_all).pack(side="left")

result_card = tk.Frame(window, bg=card_bg, bd=0,
                       highlightbackground=border, highlightthickness=1)
result_card.pack(fill="x", padx=24, pady=(0, 12))

result_inner = tk.Frame(result_card, bg=card_bg, padx=16, pady=14)
result_inner.pack(fill="x")

left_side = tk.Frame(result_inner, bg=card_bg)
left_side.pack(side="left")

tk.Label(left_side, text="Semester GPA", font=label_font,
         bg=card_bg, fg=muted).pack(anchor="w")

gpa_result_label = tk.Label(left_side, text="—", font=result_font,
                             bg=card_bg, fg="#2C2C2A")
gpa_result_label.pack(anchor="w")

grade_badge = tk.Label(result_inner, text="", font=("Segoe UI", 12, "bold"),
                       bg="#EAF3DE", fg=accent, padx=14, pady=4)
grade_badge.pack(side="right", anchor="center")

def gpa_to_letter(gpa):
    if gpa >= 4.0: return "A+"
    if gpa >= 3.7: return "A"
    if gpa >= 3.3: return "A-"
    if gpa >= 3.0: return "B+"
    if gpa >= 2.7: return "B"
    if gpa >= 2.3: return "B-"
    if gpa >= 2.0: return "C+"
    if gpa >= 1.7: return "C"
    if gpa >= 1.3: return "C-"
    if gpa >= 1.0: return "D"
    return "F"

def calculate_gpa():
    total_points  = 0.0
    total_credits = 0.0

    for course_name, course_grade, course_credits, row_frame in rows:
        grade   = course_grade.get()
        credits = course_credits.get().strip()

        if not credits and not course_name.get().strip():
            continue

        try:
            credit_value = float(credits)
            if credit_value <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                f'Credits for "{course_name.get() or "a course"}" must be a positive number.'
            )
            return

        points = grade_points.get(grade, 0.0)
        total_points  += points * credit_value
        total_credits += credit_value

    if total_credits == 0:
        messagebox.showwarning("No Data", "Please add at least one course with valid credits.")
        return

    gpa = total_points / total_credits
    gpa_result_label.config(text=f"{gpa:.2f}")
    grade_badge.config(text=f"  {gpa_to_letter(gpa)}  ")

calculate_button = tk.Button(window, text="Calculate GPA", font=button_font,
                             bg=accent, fg="white", relief="flat", bd=0,
                             activebackground=accent_dark, activeforeground="white",
                             cursor="hand2", pady=10,
                             command=calculate_gpa)
calculate_button.pack(fill="x", padx=24, pady=(0, 20))

combobox_style = ttk.Style()
combobox_style.theme_use("clam")
combobox_style.configure("TCombobox",
                          fieldbackground=card_bg,
                          background=card_bg,
                          foreground="#2C2C2A",
                          bordercolor=border,
                          arrowcolor=muted,
                          relief="flat")

window.mainloop()