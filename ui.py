import tkinter as tk
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuestionInterface:

    def __init__(self, quiz: QuizBrain):
        self.quiz = quiz
        self.window = tk.Tk()
        self.window.title("Quizzler")
        self.window.resizable(width=False, height=False)
        self.window.geometry("350x500")
        self.window.configure(padx=20, pady=20, bg=THEME_COLOR)

        self.score = 0
        self.score_label = tk.Label(self.window, text=f"Score: {self.score}", bg=THEME_COLOR, fg="white",font=("Arial", 12))
        self.score_label.grid(row=0,column=1)
        self.canvas = tk.Canvas(self.window, bg="white", height="250", width="300")
        self.quiz_text_canvas = self.canvas.create_text(150,125,
            fill="black",
            font=("Arial",20,"italic"),
            width=280,
            text="Blank"
        )
        self.canvas.grid(row=1,column=0, columnspan=2, pady=50)

        true_image = tk.PhotoImage(file="./images/true.png")
        false_image = tk.PhotoImage(file="./images/false.png")

        self.true_btn = tk.Button(image=true_image, highlightthickness=0, borderwidth=0, border=0, command=self.true_answer)
        self.true_btn.grid(row=2,column=0,)
        self.false_btn = tk.Button(image=false_image, highlightthickness=0, borderwidth=0, border=0, command=self.false_answer)
        self.false_btn.grid(row=2,column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        if self.quiz.still_has_questions():
            quiz_text = self.quiz.next_question()
            self.canvas.itemconfig(self.quiz_text_canvas, text=quiz_text)
        else:
            self.canvas.itemconfig(self.quiz_text_canvas, text="Congrats!.You've completed the quiz.")
            self.true_btn.config(state="disabled")
            self.false_btn.config(state="disabled")

    def true_answer(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_answer(self):
        self.give_feedback(self.quiz.check_answer("False"))

    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000,self.restore)

    def restore(self):
        self.canvas.config(bg="white")
        self.score_label.config(text=f"Score: {self.quiz.score}")
        self.get_next_question()
