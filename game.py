import tkinter as tk
import random

words = ["python", "hangman", "programming", "computer", "science"]

def choose_word():
    return random.choice(words)

def draw_hangman():
    canvas.delete("man")

    if mistakes >= 1:
        canvas.create_oval(180, 80, 220, 120, width=3, tags="man")
    if mistakes >= 2:
        canvas.create_line(200, 120, 200, 190, width=3, tags="man")
    if mistakes >= 3:
        canvas.create_line(200, 140, 170, 165, width=3, tags="man")
    if mistakes >= 4:
        canvas.create_line(200, 140, 230, 165, width=3, tags="man")
    if mistakes >= 5:
        canvas.create_line(200, 190, 170, 230, width=3, tags="man")
    if mistakes >= 6:
        canvas.create_line(200, 190, 230, 230, width=3, tags="man")

def check_guess():
    global word_with_blanks, mistakes

    guess = guess_entry.get().lower()
    guess_entry.delete(0, tk.END)

    if len(guess) != 1 or not guess.isalpha():
        return

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                word_with_blanks = (
                    word_with_blanks[:i] + guess + word_with_blanks[i+1:]
                )
        word_label.config(text=word_with_blanks)

        if "_" not in word_with_blanks:
            end_game(True)
    else:
        mistakes += 1
        draw_hangman()
        if mistakes == 6:
            end_game(False)

def end_game(win):
    if win:
        result_label.config(text="🎉 You Won!", fg="green")
    else:
        result_label.config(text=f"❌ You Lost! Word was: {word}", fg="red")

    guess_entry.config(state="disabled")
    guess_button.config(state="disabled")
root = tk.Tk()
root.title("Hangman Game")
root.geometry("900x600")
root.configure(bg="#f2f2f2")

main_frame = tk.Frame(root, bg="#f2f2f2")
main_frame.pack(expand=True)

title = tk.Label(
    main_frame,
    text="Hangman Game",
    font=("Arial", 32, "bold"),
    bg="#f2f2f2",
    fg="#333"
)
title.pack(pady=10)

canvas = tk.Canvas(main_frame, width=400, height=300, bg="white")
canvas.pack(pady=20)

# Gallows
canvas.create_line(50, 250, 350, 250, width=3)
canvas.create_line(100, 250, 100, 50, width=3)
canvas.create_line(100, 50, 200, 50, width=3)
canvas.create_line(200, 50, 200, 80, width=3)

word_label = tk.Label(
    main_frame,
    font=("Arial", 28),
    bg="#f2f2f2",
    fg="#333"
)
word_label.pack(pady=15)

input_frame = tk.Frame(main_frame, bg="#f2f2f2")
input_frame.pack(pady=10)

guess_entry = tk.Entry(input_frame, width=5, font=("Arial", 22))
guess_entry.pack(side="left", padx=10)

guess_button = tk.Button(
    input_frame,
    text="Guess",
    font=("Arial", 18),
    bg="#2c3e50",
    fg="white",
    command=check_guess
)
guess_button.pack(side="left", padx=10)

result_label = tk.Label(
    main_frame,
    font=("Arial", 24),
    bg="#f2f2f2"
)
result_label.pack(pady=15)
word = choose_word()
word_with_blanks = "_" * len(word)
mistakes = 0
word_label.config(text=word_with_blanks)

root.mainloop()
