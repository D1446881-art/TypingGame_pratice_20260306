import random
import time
from tkinter import *
from tkinter import messagebox

# 資料格式定義
WORD_BANKS = {
    "Normal": ["apple", "banana", "keyboard", "window", "cherry", "happy"],
    "Hard": ["binary search", "linked list", "cloud storage", "data structure"],
    "Nightmare": [
        "Practice makes perfect.",
        "Accuracy is more important than speed.",
        "Stay focused and trust the process.",
    ],
}


class TypingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Speed Typing Challenge")
        self.root.geometry("600x650")
        self.root.configure(bg="#1e272e")

        # 遊戲變數
        self.word_list = []
        self.default_time = 10
        self.current_round = 0
        self.total_rounds = 0
        self.topic = ""
        self.score = 0
        self.start_time = 0
        self.total_chars = 0
        self.timer_id = None
        self.difficulty = ""

        self.setup_ui()

    def setup_ui(self):
        # 標題 (Exercise 1)
        Label(
            self.root,
            text="Exercise 1: SPEED TYPING CHALLENGE",
            font=("Impact", 20),
            fg="#ffa801",
            bg="#1e272e",
        ).pack(pady=10)

        # 回合數輸入 (Step 1)
        input_frame = Frame(self.root, bg="#1e272e")
        input_frame.pack(pady=5)
        Label(input_frame, text="Rounds:", fg="white", bg="#1e272e").pack(side=LEFT)
        self.rounds_entry = Entry(
            input_frame, width=5, bg="#2f3640", fg="white", insertbackground="white"
        )
        self.rounds_entry.insert(0, "5")
        self.rounds_entry.pack(side=LEFT, padx=5)

        # 難度選擇 (Step 2)
        diff_frame = Frame(self.root, bg="#1e272e")
        diff_frame.pack(pady=10)
        Button(
            diff_frame,
            text="Normal",
            command=lambda: self.set_diff("Normal"),
            bg="#485460",
            fg="white",
        ).pack(side=LEFT, padx=5)
        Button(
            diff_frame,
            text="Hard",
            command=lambda: self.set_diff("Hard"),
            bg="#485460",
            fg="white",
        ).pack(side=LEFT, padx=5)
        Button(
            diff_frame,
            text="Nightmare",
            command=lambda: self.set_diff("Nightmare"),
            bg="#485460",
            fg="white",
        ).pack(side=LEFT, padx=5)

        self.diff_display = Label(
            self.root, text="Difficulty: Not Selected", fg="#d2dae2", bg="#1e272e"
        )
        self.diff_display.pack()

        # 開始按鈕 (Step 3)
        self.start_btn = Button(
            self.root,
            text="Start Game",
            command=self.start_game,
            font=("Arial", 12, "bold"),
            bg="#ffa801",
            fg="black",
            width=15,
        )
        self.start_btn.pack(pady=15)

        # 題目顯示區 (即時顏色回饋關鍵)
        # 我們將使用 Text 元件來實現逐字變色
        self.display_text = Text(
            self.root,
            font=("Courier New", 28, "bold"),
            height=2,
            width=25,
            bg="#1e272e",
            bd=0,
            highlightthickness=0,
            wrap=WORD,
        )
        self.display_text.tag_configure("correct", foreground="#05c46b")
        self.display_text.tag_configure("wrong", foreground="#ff3f34")
        self.display_text.tag_configure("normal", foreground="white")
        self.display_text.pack(pady=20)
        self.display_text.config(state=DISABLED)

        # 倒數計時與回合
        self.info_label = Label(
            self.root,
            text="Time: 0.0s | Round: 0",
            font=("Arial", 12),
            fg="#d2dae2",
            bg="#1e272e",
        )
        self.info_label.pack()

        # 輸入框 (Step 4)
        self.entry = Entry(
            self.root,
            font=("Courier New", 18),
            width=30,
            justify="center",
            bg="#2f3640",
            fg="white",
            insertbackground="white",
            relief=FLAT,
        )
        self.entry.pack(pady=20, ipady=8)
        self.entry.bind("<KeyRelease>", self.check_realtime)
        self.entry.bind("<Return>", self.handle_enter)  # Step 5: Enter 判定

        # 最終成績結算
        self.result_label = Label(
            self.root, text="", font=("Arial", 14, "bold"), bg="#1e272e", fg="#ffffff"
        )
        self.result_label.pack(pady=10)

    def set_diff(self, mode):
        self.difficulty = mode
        self.word_list = WORD_BANKS[mode]
        self.default_time = 15 if mode == "Nightmare" else 10
        self.diff_display.config(text=f"Difficulty: {mode}", fg="#ffa801")

    def start_game(self):
        if not self.difficulty:
            messagebox.showwarning("Warning", "Please select difficulty first!")
            return
        try:
            self.total_rounds = int(self.rounds_entry.get())
            self.current_round, self.score, self.total_chars = 0, 0, 0
            self.start_time = time.time()
            self.result_label.config(text="")
            self.next_round()
        except ValueError:
            messagebox.showerror("Error", "Rounds must be a number!")

    def next_round(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        if self.current_round >= self.total_rounds:
            self.end_game()
            return

        self.current_round += 1
        self.count = self.default_time
        self.topic = random.choice(self.word_list)

        self.update_display_text("")  # 初始化題目顏色
        self.info_label.config(
            text=f"Time: {self.count}s | Round: {self.current_round}/{self.total_rounds}"
        )
        self.entry.delete(0, END)
        self.entry.focus_set()
        self.countdown()

    def countdown(self):
        if self.count > 0:
            self.count = round(self.count - 0.1, 1)
            self.info_label.config(
                text=f"Time: {self.count}s | Round: {self.current_round}/{self.total_rounds}"
            )
            self.timer_id = self.root.after(100, self.countdown)
        else:
            self.next_round()

    def update_display_text(self, user_input):
        """實作即時顏色回饋 (逐字變色)"""
        self.display_text.config(state=NORMAL)
        self.display_text.delete("1.0", END)

        for i, char in enumerate(self.topic):
            if i < len(user_input):
                if user_input[i] == char:
                    self.display_text.insert(END, char, "correct")
                else:
                    self.display_text.insert(END, char, "wrong")
            else:
                self.display_text.insert(END, char, "normal")

        self.display_text.tag_add("center", "1.0", "end")
        self.display_text.tag_configure("center", justify="center")
        self.display_text.config(state=DISABLED)

    def check_realtime(self, event):
        self.update_display_text(self.entry.get())

    def handle_enter(self, event):
        user_text = self.entry.get()
        if user_text == self.topic:
            self.score += 1
            self.total_chars += len(self.topic)
            # 正確提示回饋 (可以加音效或閃爍)
            self.next_round()
        else:
            # 錯誤提示回饋
            self.entry.config(bg="#ff3f34")
            self.root.after(200, lambda: self.entry.config(bg="#2f3640"))

    def end_game(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        total_time = time.time() - self.start_time
        wpm = round((self.total_chars / 5) / (max(total_time, 1) / 60))

        self.display_text.config(state=NORMAL)
        self.display_text.delete("1.0", END)
        self.display_text.insert(END, "CHALLENGE COMPLETE!", "correct")
        self.display_text.config(state=DISABLED)

        self.result_label.config(
            text=f"Final Score: {self.score}/{self.total_rounds}\nTyping Speed: {wpm} WPM"
        )


if __name__ == "__main__":
    root = Tk()
    game = TypingGame(root)
    root.mainloop()
