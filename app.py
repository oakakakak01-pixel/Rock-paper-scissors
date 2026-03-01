from flask import Flask, render_template, request
import random

app = Flask(__name__)

class Game:
    def __init__(self):
        self.score = 0 

    def add_score(self): 
        self.score += 1

    def reset_score(self): 
        self.score = 0

class RPSGame(Game):
    def __init__(self):
        super().__init__()
        self.choices = ["ค้อน", "กรรไกร", "กระดาษ"]
        self.computer_choice = ""
        self.result = ""

    def play(self, user_choice):
        self.computer_choice = random.choice(self.choices)

        if user_choice == self.computer_choice:
            self.result = "เสมอ"
        elif (
            (user_choice == "ค้อน" and self.computer_choice == "กรรไกร") or
            (user_choice == "กรรไกร" and self.computer_choice == "กระดาษ") or
            (user_choice == "กระดาษ" and self.computer_choice == "ค้อน")
        ):
            self.result = "ชนะ"
            self.add_score()
        else:
            self.result = "แพ้"

game = RPSGame()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_choice = request.form["choice"]
        game.play(user_choice)

    return render_template("index.html", game=game)
