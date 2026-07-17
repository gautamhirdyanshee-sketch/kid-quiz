# =====================================================
#   🌈 Kids Quiz App - Fun & Colorful!
#   10 Easy Questions for Kids
#   Features: Colorful UI, Score, Fun Emojis
# =====================================================

import tkinter as tk
from tkinter import font as tkfont
import random

# =====================================================
# 10 FUN QUESTIONS FOR KIDS
# =====================================================
QUESTIONS = [
    {
        "question": "🐘 What sound does a Lion make?",
        "options": ["Moo", "Roar", "Bark", "Meow"],
        "answer": "B"
    },
    {
        "question": "🌈 How many colors are in a Rainbow?",
        "options": ["5", "6", "7", "8"],
        "answer": "C"
    },
    {
        "question": "🍎 What color is a ripe Apple?",
        "options": ["Blue", "Yellow", "Red", "Purple"],
        "answer": "C"
    },
    {
        "question": "☀️ How many days are in a week?",
        "options": ["5", "6", "7", "8"],
        "answer": "C"
    },
    {
        "question": "🐟 Where do Fish live?",
        "options": ["In trees", "In water", "In sand", "In sky"],
        "answer": "B"
    },
    {
        "question": "🌙 What comes out at Night in the sky?",
        "options": ["Sun", "Rainbow", "Moon & Stars", "Clouds"],
        "answer": "C"
    },
    {
        "question": "🐄 What do we get from Cows?",
        "options": ["Eggs", "Honey", "Milk", "Wool"],
        "answer": "C"
    },
    {
        "question": "✏️ What do we use to write on paper?",
        "options": ["Spoon", "Pencil", "Brush", "Fork"],
        "answer": "B"
    },
    {
        "question": "🔢 What is 5 + 3?",
        "options": ["6", "7", "8", "9"],
        "answer": "C"
    },
    {
        "question": "🌍 What shape is the Earth?",
        "options": ["Flat", "Square", "Round", "Triangle"],
        "answer": "C"
    },
]

# =====================================================
# COLORS — Bright & Fun for Kids!
# =====================================================
BG       = "#fff9f0"       # Warm white background
PINK     = "#ff6b9d"       # Pink
PURPLE   = "#c084fc"       # Purple
BLUE     = "#60a5fa"       # Blue
GREEN    = "#4ade80"       # Green
YELLOW   = "#fbbf24"       # Yellow
ORANGE   = "#fb923c"       # Orange
RED      = "#f87171"       # Red
DARK     = "#1e1b4b"       # Dark text

# Option button colors — one per option
OPT_COLORS = ["#ff6b9d", "#60a5fa", "#fb923c", "#c084fc"]

# =====================================================
# MAIN APP
# =====================================================
class KidsQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌈 Kids Quiz!")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)
        self.root.geometry("550x580")

        # Fonts
        self.big_font    = tkfont.Font(family="Comic Sans MS", size=22, weight="bold")
        self.title_font  = tkfont.Font(family="Comic Sans MS", size=16, weight="bold")
        self.opt_font    = tkfont.Font(family="Comic Sans MS", size=13, weight="bold")
        self.small_font  = tkfont.Font(family="Comic Sans MS", size=11)
        self.score_font  = tkfont.Font(family="Comic Sans MS", size=28, weight="bold")

        # State
        self.questions     = QUESTIONS[:]
        self.current_index = 0
        self.score         = 0
        self.answered      = False

        self.show_welcome()

    # ─── Clear Screen ───
    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    # ─── Welcome Screen ───
    def show_welcome(self):
        self.clear()

        tk.Label(self.root, text="🌈", font=tkfont.Font(size=60),
                 bg=BG).pack(pady=(30, 0))

        tk.Label(self.root, text="Kids Quiz Time!",
                 font=self.big_font, bg=BG, fg=PINK).pack()

        tk.Label(self.root, text="Answer 10 fun questions!",
                 font=self.small_font, bg=BG, fg=PURPLE).pack(pady=5)

        # Fun stars decoration
        tk.Label(self.root, text="⭐ ⭐ ⭐ ⭐ ⭐",
                 font=self.title_font, bg=BG, fg=YELLOW).pack(pady=5)

        tk.Label(self.root,
                 text="Choose the right answer\nand get a star! ⭐",
                 font=self.small_font, bg=BG, fg=DARK,
                 justify="center").pack(pady=10)

        # Start button — big and colorful
        tk.Button(self.root,
                  text="  🚀 Let's Play!  ",
                  font=self.title_font,
                  bg=GREEN, fg="white",
                  activebackground="#22c55e",
                  relief="flat",
                  padx=20, pady=12,
                  cursor="hand2",
                  command=self.start_quiz).pack(pady=25)

    # ─── Start Quiz ───
    def start_quiz(self):
        self.current_index = 0
        self.score         = 0
        self.show_question()

    # ─── Question Screen ───
    def show_question(self):
        self.clear()
        self.answered = False

        q     = self.questions[self.current_index]
        total = len(self.questions)

        # ── Top bar: question number & score ──
        top = tk.Frame(self.root, bg=PURPLE, pady=8)
        top.pack(fill="x")

        tk.Label(top,
                 text=f"Question {self.current_index + 1} of {total}",
                 font=self.small_font, bg=PURPLE, fg="white").pack(side="left", padx=15)

        tk.Label(top,
                 text=f"⭐ Score: {self.score}",
                 font=self.small_font, bg=PURPLE, fg=YELLOW).pack(side="right", padx=15)

        # ── Progress dots ──
        dots_frame = tk.Frame(self.root, bg=BG)
        dots_frame.pack(pady=8)
        for i in range(total):
            color = GREEN if i < self.current_index else (PURPLE if i == self.current_index else "#d1d5db")
            tk.Label(dots_frame, text="●", font=tkfont.Font(size=12),
                     bg=BG, fg=color).pack(side="left", padx=2)

        # ── Question box ──
        q_frame = tk.Frame(self.root, bg=YELLOW, padx=15, pady=15,
                           relief="ridge", bd=3)
        q_frame.pack(fill="x", padx=20, pady=5)

        tk.Label(q_frame, text=q["question"],
                 font=self.title_font, bg=YELLOW, fg=DARK,
                 wraplength=470, justify="center").pack()

        # ── Option Buttons ──
        opts_frame = tk.Frame(self.root, bg=BG)
        opts_frame.pack(pady=10, padx=20, fill="x")

        self.opt_buttons = {}
        labels = ["A", "B", "C", "D"]

        for i, (label, option) in enumerate(zip(labels, q["options"])):
            color = OPT_COLORS[i]
            btn = tk.Button(
                opts_frame,
                text=f"{label}  {option}",
                font=self.opt_font,
                bg=color, fg="white",
                activebackground=color,
                relief="flat",
                padx=10, pady=10,
                cursor="hand2",
                width=22,
                command=lambda l=label: self.check_answer(l)
            )
            # Place in 2x2 grid
            btn.grid(row=i//2, column=i%2, padx=8, pady=6, sticky="ew")
            self.opt_buttons[label] = btn

        opts_frame.columnconfigure(0, weight=1)
        opts_frame.columnconfigure(1, weight=1)

        # ── Feedback label (shows after answering) ──
        self.feedback_var = tk.StringVar(value="")
        self.feedback_label = tk.Label(self.root,
                                       textvariable=self.feedback_var,
                                       font=self.title_font,
                                       bg=BG, fg=GREEN)
        self.feedback_label.pack(pady=5)

        # ── Next button (hidden until answered) ──
        self.next_btn = tk.Button(
            self.root,
            text="Next ➡️",
            font=self.title_font,
            bg=BLUE, fg="white",
            activebackground="#3b82f6",
            relief="flat",
            padx=20, pady=10,
            cursor="hand2",
            state="disabled",
            command=self.next_question
        )
        self.next_btn.pack(pady=5)

    # ─── Check Answer ───
    def check_answer(self, selected):
        if self.answered:
            return

        self.answered = True
        q       = self.questions[self.current_index]
        correct = q["answer"]

        # Disable all buttons
        for btn in self.opt_buttons.values():
            btn.config(state="disabled")

        if selected == correct:
            self.score += 1
            self.opt_buttons[selected].config(bg=GREEN)
            self.feedback_var.set("🎉 Correct! Well done!")
            self.feedback_label.config(fg=GREEN)
        else:
            self.opt_buttons[selected].config(bg=RED)
            self.opt_buttons[correct].config(bg=GREEN)
            self.feedback_var.set(f"❌ Oops! Correct was {correct}!")
            self.feedback_label.config(fg=RED)

        self.next_btn.config(state="normal")

    # ─── Next Question ───
    def next_question(self):
        self.current_index += 1
        if self.current_index < len(self.questions):
            self.show_question()
        else:
            self.show_result()

    # ─── Result Screen ───
    def show_result(self):
        self.clear()
        total   = len(self.questions)
        percent = (self.score / total) * 100

        # Pick emoji & message based on score
        if percent == 100:
            emoji, msg, color = "🏆", "PERFECT! You're a Star!", GREEN
        elif percent >= 70:
            emoji, msg, color = "😄", "Great Job! Keep it up!", BLUE
        elif percent >= 50:
            emoji, msg, color = "🙂", "Good Try! Practice more!", ORANGE
        else:
            emoji, msg, color = "😊", "Don't worry! Try again!", PINK

        tk.Label(self.root, text=emoji,
                 font=tkfont.Font(size=70), bg=BG).pack(pady=(30, 0))

        tk.Label(self.root, text=msg,
                 font=self.title_font, bg=BG, fg=color).pack(pady=5)

        tk.Label(self.root,
                 text=f"You got {self.score} out of {total}!",
                 font=self.big_font, bg=BG, fg=DARK).pack(pady=5)

        # Show stars earned
        stars = "⭐" * self.score + "☆" * (total - self.score)
        tk.Label(self.root, text=stars,
                 font=tkfont.Font(size=16), bg=BG).pack(pady=5)

        tk.Label(self.root, text=f"Score: {percent:.0f}%",
                 font=self.title_font, bg=BG, fg=PURPLE).pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="🔄 Play Again!",
                  font=self.title_font,
                  bg=GREEN, fg="white",
                  activebackground="#22c55e",
                  relief="flat", padx=15, pady=10,
                  cursor="hand2",
                  command=self.start_quiz).pack(side="left", padx=10)

        tk.Button(btn_frame, text="🏠 Home",
                  font=self.title_font,
                  bg=PINK, fg="white",
                  activebackground="#f472b6",
                  relief="flat", padx=15, pady=10,
                  cursor="hand2",
                  command=self.show_welcome).pack(side="left", padx=10)


# =====================================================
# RUN THE APP
# =====================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = KidsQuizApp(root)
    root.mainloop()
