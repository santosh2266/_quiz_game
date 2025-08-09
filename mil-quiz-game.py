import tkinter as tk
from tkinter import messagebox

# ==== Quiz data ====
question_bank = [
    {"text": "Where was India's first national Museum opened ?", "answer": "D"},
    {"text": "The worlds nation 5G mobile network was launched by which country ?", "answer": "C"},
    {"text": "The father of Indian missile technology is _________________ ", "answer": "D"},
    {"text": "The green planet in the solar system is ? ", "answer": "A"},
    {"text": "Who is known as the Father of Python Programming Language ?", "answer": "C"}
]

options = [
    ["A. Delhi","B. Hyderabad", "C. Rajasthan", "D. Mumbai"],
    ["A. Japan", "B. Asia", "C. South Korea", "D. Malaysia"],
    ["A. Dr Homi Bhabha","B. Dr Chidambaram", "C. Dr U.R. Rao", "D. Dr A.P.J. Abdul Kalam"],
    ["A. Uranus", "B. Mars", "C. Venus", "D. Earth"],
    ["A. Dennis Ritchie", "B. Guido van Rossem", "C. Guido van Rossum", "D. James Gosling"]
]

score = 0
current_q = 0

# ==== Functions ====
def check_answer(user_guess, correct_answer):
    return user_guess == correct_answer

def next_question():
    global current_q, score
    user_answer = selected_option.get()
    if user_answer == "":
        messagebox.showwarning("Warning", "Please select an option!")
        return

    correct_answer = question_bank[current_q]["answer"]
    if check_answer(user_answer, correct_answer):
        score += 1

    current_q += 1
    if current_q >= len(question_bank):
        messagebox.showinfo("Quiz Completed", f"Your Score: {score}/{len(question_bank)}")
        root.destroy()
    else:
        load_question()

def load_question():
    question_label.config(text=question_bank[current_q]["text"])
    selected_option.set("")
    for i in range(4):
        option_buttons[i].config(text=options[current_q][i], value=options[current_q][i][0])

# ==== Tkinter Window ====
root = tk.Tk()
root.title("Milestone Quiz Game")
root.geometry("600x400")

selected_option = tk.StringVar()  # <-- Yeh ab root ke baad hai

title_label = tk.Label(root, text="WELCOME TO MILESTONE QUIZ GAME !!!",
                       font=("Arial", 16, "bold"))
title_label.pack(pady=10)

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=500)
question_label.pack(pady=20)

option_buttons = []
for i in range(4):
    rb = tk.Radiobutton(root, text="", variable=selected_option, value="",
                        font=("Arial", 12), anchor="w")
    rb.pack(fill="x", padx=50, pady=5)
    option_buttons.append(rb)

next_btn = tk.Button(root, text="Next", font=("Arial", 14), command=next_question)
next_btn.pack(pady=20)

load_question()
root.mainloop()
