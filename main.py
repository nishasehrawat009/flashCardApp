import tkinter as tk
from tkinter import simpledialog
import json

# Load flashcards
try:
    with open("flashcards.json", "r") as file:
        cards = json.load(file)
except:
    cards = [
        {"question": "What is the capital of India?", "answer": "New Delhi"}
    ]

index = 0


def save_cards():
    with open("flashcards.json", "w") as file:
        json.dump(cards, file, indent=4)


def show_question():
    card.config(text=cards[index]["question"])


def show_answer():
    card.config(text=cards[index]["answer"])


def next_card():
    global index
    index = (index + 1) % len(cards)
    show_question()


def previous_card():
    global index
    index = (index - 1) % len(cards)
    show_question()


def add_card():
    global index

    question = simpledialog.askstring("Add Flashcard", "Enter Question:")
    if not question:
        return

    answer = simpledialog.askstring("Add Flashcard", "Enter Answer:")
    if not answer:
        return

    cards.append({
        "question": question,
        "answer": answer
    })

    save_cards()
    index = len(cards) - 1
    show_question()


# Window
root = tk.Tk()
root.title("Flashcard Quiz App")
root.geometry("500x350")

card = tk.Label(
    root,
    text="",
    font=("Arial", 18),
    wraplength=450
)
card.pack(pady=30)

tk.Button(root, text="Show Answer", command=show_answer).pack(pady=5)
tk.Button(root, text="Add Flashcard", command=add_card).pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=20)

tk.Button(frame, text="Previous", command=previous_card).grid(row=0, column=0, padx=20)
tk.Button(frame, text="Next", command=next_card).grid(row=0, column=1, padx=20)

show_question()

root.mainloop()