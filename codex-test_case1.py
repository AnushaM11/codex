import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import random

# ───────────────────────────────────────────────
#          ICSE CLASS 10 MATH PYQs (Hardcoded)
# ───────────────────────────────────────────────
QUADRATIC_PYQS = [
    {"question": "Solve the quadratic equation x² - 5x + 6 = 0.", 
     "answer": "x = 2 or x = 3"},
    {"question": "Solve x² - 3(x + 3) = 0. Give answer correct to two significant figures.", 
     "answer": "x ≈ 4.9 or x ≈ -1.9"},
    {"question": "Solve 4x² - 5x - 3 = 0 correct to two decimal places.", 
     "answer": "x ≈ 1.69 or x ≈ -0.44"},
    {"question": "If 1/2 is a root of the equation x² - mx - 5/4 = 0, find the value of m.", 
     "answer": "m = -2"},
    {"question": "The product of two consecutive natural multiples of 3 is 810. Find the numbers.", 
     "answer": "27 and 30"},
    {"question": "Solve x² + 7x = 7 correct to two decimal places.", 
     "answer": "x ≈ -0.18 or x ≈ -6.82"},
    {"question": "Find the value of k for which the equation x² + 4kx + (k² - k + 2) = 0 has equal roots.", 
     "answer": "No real value of k"},
    {"question": "Solve x² - 4x - 8 = 0 correct to three significant figures.", 
     "answer": "x ≈ 5.24 or x ≈ -1.24"},
    {"question": "The sum of the ages of two brothers is 47 years and the product of their ages is 550 years. Find their ages.", 
     "answer": "25 and 22"},
    {"question": "Solve x² - 7x + 3 = 0 correct to two decimal places.", 
     "answer": "x ≈ 6.54 or x ≈ 0.46"}
]

LINEAR_INEQUATIONS_PYQS = [
    {"question": "Solve the inequality x/2 + 5 > 4x - 1 and represent the solution on the number line.", 
     "answer": "x < 12/7"},
    {"question": "Given x ∈ R, solve the inequality 2x - 3 ≥ x + 1/3 > 2x - 5/3.", 
     "answer": "x ≥ 10/3"},
    {"question": "Solve the inequality -8/3 < -1 - 2x/3 ≤ 7/3, x ∈ R.", 
     "answer": "-1/2 ≤ x < 5/2"},
    {"question": "Solve the inequality 3(x + 4) ≥ 15.", 
     "answer": "x ≥ 1"},
    {"question": "Solve the inequality 2(x - 3) < 4x + 5.", 
     "answer": "x > -11/2"},
    {"question": "Solve the inequality 2x - 5 ≤ 5x + 4 < 29 where x is an integer.", 
     "answer": "x = -3, -2, -1, 0, 1, 2, 3, 4"},
    {"question": "Solve x/3 ≤ x/3 + 1 < 1/3, x ∈ R.", 
     "answer": "1.6 ≤ x < 3"},
    {"question": "Solve (3x + 15)/5 ≤ 2x + 3 ≤ (3x + 15)/2, x ∈ R.", 
     "answer": "0 ≤ x ≤ 9"},
    {"question": "Solve -x/3 ≤ x/2 - 4/3 < 1/6, x ∈ R.", 
     "answer": "8/5 ≤ x < 3"},
    {"question": "Solve the inequality 2x - 5 < 7.", 
     "answer": "x < 6"}
]

class CodexApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Codex - ICSE Class 10 Math")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f4f8")

        # Variables
        self.current_page = "intro"
        self.selected_topics = []
        self.quiz_questions = []
        self.user_answers = {}
        self.quiz_submitted = False

        # Frames
        self.main_frame = tk.Frame(root, bg="#f0f4f8")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.show_intro()

    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_intro(self):
        self.clear_frame()
        self.current_page = "intro"

        title = tk.Label(self.main_frame, text="Codex", font=("Helvetica", 48, "bold"), bg="#f0f4f8", fg="#2e86de")
        title.pack(pady=40)

        subtitle = tk.Label(self.main_frame, text="Anti-Complacency Practice for ICSE Class 10 Mathematics",
                            font=("Helvetica", 16), bg="#f0f4f8", fg="#333")
        subtitle.pack(pady=10)

        enter_btn = ttk.Button(self.main_frame, text="Enter Codex →", command=self.show_subjects, style="Accent.TButton")
        enter_btn.pack(pady=40)

        # Style for button
        style = ttk.Style()
        style.configure("Accent.TButton", font=("Helvetica", 16, "bold"), padding=20)

    def show_subjects(self):
        self.clear_frame()
        self.current_page = "subjects"

        title = tk.Label(self.main_frame, text="Select Subject", font=("Helvetica", 28, "bold"), bg="#f0f4f8", fg="#333")
        title.pack(pady=40)

        math_frame = tk.Frame(self.main_frame, bg="#667eea", bd=5, relief="raised")
        math_frame.pack(pady=20, padx=100, fill="x")

        math_btn = tk.Button(math_frame, text="Mathematics", font=("Helvetica", 32, "bold"),
                             bg="#667eea", fg="white", bd=0, command=self.show_topics)
        math_btn.pack(pady=60, padx=60)

    def show_topics(self):
        self.clear_frame()
        self.current_page = "topics"

        title = tk.Label(self.main_frame, text="Choose Topics", font=("Helvetica", 28, "bold"), bg="#f0f4f8", fg="#333")
        title.pack(pady=30)

        tk.Label(self.main_frame, text="Select 1 or 2 topics:", font=("Helvetica", 14), bg="#f0f4f8").pack(pady=10)

        self.quad_var = tk.BooleanVar()
        self.linear_var = tk.BooleanVar()

        ttk.Checkbutton(self.main_frame, text="Quadratic Equations", variable=self.quad_var,
                        style="Large.TCheckbutton").pack(pady=10, anchor="w", padx=150)
        ttk.Checkbutton(self.main_frame, text="Linear Inequations", variable=self.linear_var,
                        style="Large.TCheckbutton").pack(pady=10, anchor="w", padx=150)

        style = ttk.Style()
        style.configure("Large.TCheckbutton", font=("Helvetica", 16))

        generate_btn = ttk.Button(self.main_frame, text="Generate Practice Test", command=self.generate_quiz, style="Accent.TButton")
        generate_btn.pack(pady=40)

    def generate_quiz(self):
        selected = []
        if self.quad_var.get():
            selected.append("quadratic")
        if self.linear_var.get():
            selected.append("linear")

        if len(selected) == 0 or len(selected) > 2:
            messagebox.showwarning("Selection Error", "Please select 1 or 2 topics.")
            return

        self.selected_topics = selected
        questions = []

        for topic in selected:
            pyqs = QUADRATIC_PYQS if topic == "quadratic" else LINEAR_INEQUATIONS_PYQS
            random.shuffle(pyqs)
            questions.extend(pyqs[:10])

        random.shuffle(questions)
        self.quiz_questions = questions
        self.user_answers = {}
        self.quiz_submitted = False

        self.show_quiz()

    def show_quiz(self):
        self.clear_frame()
        self.current_page = "quiz"

        title = tk.Label(self.main_frame, text="Practice Test", font=("Helvetica", 28, "bold"), bg="#f0f4f8", fg="#333")
        title.pack(pady=20)

        tk.Label(self.main_frame, text=f"Total questions: {len(self.quiz_questions)}", 
                 font=("Helvetica", 14), bg="#f0f4f8").pack(pady=5)

        self.scroll_frame = tk.Frame(self.main_frame, bg="#f0f4f8")
        self.scroll_frame.pack(fill="both", expand=True)

        canvas = tk.Canvas(self.scroll_frame, bg="#f0f4f8")
        scrollbar = ttk.Scrollbar(self.scroll_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f0f4f8")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.answer_entries = []

        for i, q in enumerate(self.quiz_questions):
            q_frame = tk.Frame(scrollable_frame, bg="#f0f4f8", bd=1, relief="groove")
            q_frame.pack(fill="x", pady=10, padx=10)

            tk.Label(q_frame, text=f"Q{i+1}: {q['question']}", font=("Helvetica", 12, "bold"),
                     bg="#f0f4f8", justify="left", wraplength=700).pack(anchor="w", padx=10, pady=5)

            entry = tk.Entry(q_frame, width=60, font=("Helvetica", 11))
            entry.pack(anchor="w", padx=10, pady=5)
            self.answer_entries.append(entry)

        submit_btn = ttk.Button(self.main_frame, text="Submit & Check Results", command=self.show_results, style="Accent.TButton")
        submit_btn.pack(pady=20)

    def show_results(self):
        self.clear_frame()
        self.current_page = "results"

        title = tk.Label(self.main_frame, text="Results", font=("Helvetica", 28, "bold"), bg="#f0f4f8", fg="#333")
        title.pack(pady=20)

        score = 0
        scroll_frame = tk.Frame(self.main_frame, bg="#f0f4f8")
        scroll_frame.pack(fill="both", expand=True)

        canvas = tk.Canvas(scroll_frame, bg="#f0f4f8")
        scrollbar = ttk.Scrollbar(scroll_frame, orient="vertical", command=canvas.yview)
        result_frame = tk.Frame(canvas, bg="#f0f4f8")

        result_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=result_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for i, q in enumerate(self.quiz_questions):
            user = self.answer_entries[i].get().strip().lower()
            correct = q["answer"].strip().lower()
            is_correct = user == correct

            if is_correct:
                score += 1

            item_frame = tk.Frame(result_frame, bg="#f0f4f8", bd=1, relief="groove")
            item_frame.pack(fill="x", pady=8, padx=10)

            tk.Label(item_frame, text=f"Q{i+1}: {q['question']}", font=("Helvetica", 11, "bold"),
                     bg="#f0f4f8", justify="left", wraplength=700).pack(anchor="w", padx=10, pady=5)

            tk.Label(item_frame, text=f"Your answer: {user or '(not answered)'}", 
                     fg="green" if is_correct else "red", bg="#f0f4f8").pack(anchor="w", padx=20)

            if not is_correct:
                tk.Label(item_frame, text=f"Correct: {q['answer']}", fg="green", bg="#f0f4f8").pack(anchor="w", padx=20)
            else:
                tk.Label(item_frame, text="Correct ✓", fg="green", font=("Helvetica", 10, "bold"), bg="#f0f4f8").pack(anchor="w", padx=20)

        score_label = tk.Label(self.main_frame, text=f"Final Score: {score} / {len(self.quiz_questions)}",
                               font=("Helvetica", 20, "bold"), bg="#f0f4f8", fg="#2e86de")
        score_label.pack(pady=20)

        reset_btn = ttk.Button(self.main_frame, text="Start New Practice", command=self.show_intro, style="Accent.TButton")
        reset_btn.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    style = ttk.Style()
    style.configure("Accent.TButton", font=("Helvetica", 14, "bold"), padding=10)
    app = CodexApp(root)
    root.mainloop()