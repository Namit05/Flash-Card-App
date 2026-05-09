from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn={}
try :
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError :
    original_data= pandas.read_csv("data/german_words.csv")
    to_learn=original_data.to_dict(orient="records")
else :
        to_learn = data.to_dict(orient="records")



def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(title_text, text="German", fill="Black")
    canvas.itemconfig(word_text, text=current_card["German"], fill="Black")
    canvas.itemconfig(card_background, image=card_front_image)
    window.after(3000, func=flip_card)


def flip_card():
    canvas.itemconfig(title_text, text="English", fill="White")
    canvas.itemconfig(word_text, text=current_card["English"], fill="White")
    canvas.itemconfig(card_background, image=card_back_img)

def is_known() :
    to_learn.remove(current_card)
    data=pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()


window = Tk()
window.title("Flash Card")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=flip_card)

canvas = Canvas(
    width=800,
    height=526,
)


card_front_image = PhotoImage(file="images/card_front.png")
card_back_img = PhotoImage(file="images/card_back.png")
card_background = canvas.create_image(400, 263, image=card_front_image)
title_text = canvas.create_text(400, 150, text="", font=("arial", 40, "italic"))
word_text = canvas.create_text(400, 263, text="", font=("arial", 60, "bold"))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(column=0, row=0, columnspan=2)


cross_image = PhotoImage(file="images/wrong.png")
unknown_button = Button(image=cross_image, highlightthickness=0, command=next_card)
unknown_button.grid(column=0, row=1)
check_image = PhotoImage(file="images/right.png")
known_button = Button(image=check_image, highlightthickness=0, command=is_known)
known_button.grid(column=1, row=1)

next_card()

window.mainloop()
