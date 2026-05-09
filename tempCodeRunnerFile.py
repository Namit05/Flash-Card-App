to_learn=data.to_dict(orient="records")



def next_card():
    current_card= random.choice(to_learn)
    canvas.itemconfig(title_text,text="French")
    canvas.itemconfig(word_text,text=current_card["French"])
    



window = Tk()
window.title("Flash Card")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526, )


card_image = PhotoImage(file="images/card_front.png")
canvas.image = card_image
canvas.create_image(400, 263, image=card_image)
title_text=canvas.create_text(400,150,text="Title",font=("arial",40,"italic"))
word_text=canvas.create_text(400,263,text="Word",font=("arial",60,"bold"))
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)
canvas.grid(column=0, row=0,columnspan=2)



cross_image=PhotoImage(file="images/wrong.png")
unknown_button=Button(image=cross_image,highlightthickness=0,command=next_card)
unknown_button.grid(column=0,row=1)
check_image=PhotoImage(file="images/right.png")
known_button=Button(image=check_image,highlightthickness=0,command=next_card)
known_button.grid(column=1,row=1)

window.mainloop()