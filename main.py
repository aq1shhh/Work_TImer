from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps=0
timer=None

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text,text="00:00")
    timer_label.config(text="Timer")
    checkmark_label.config(text="")
    global reps
    reps=0
# ---------------------------- TIMER MECHANISM ------------------------------- #
def click_start():
    global reps
    reps +=1
    work_sec=(WORK_MIN*60)
    short_break_secs=(SHORT_BREAK_MIN*60)
    long_break_secs=(LONG_BREAK_MIN*60)

    if reps%2==0:
        countdown(short_break_secs)
        timer_label.config(text="Short Break",fg=PINK)
    elif reps/2!=0 or reps==0:
        countdown(work_sec)
        timer_label.config(text="Work Babyyyy")

    elif reps%8==0:
        countdown(long_break_secs)
        timer_label.config(text="Long Break",fg=RED)

# ---------------------------- UI SETUP ------------------------------- #

window=Tk()
window.title("pomodora")
window.config(padx=100,pady=50,bg=YELLOW)


#creating a label above tomato image canvas
timer_label=Label(text="Timer",fg=GREEN,font=(FONT_NAME,20,"bold"),bg=YELLOW)
timer_label.grid(column=2,row=1)

#converting in tkinter suitable format PhotoImage class lets you hold a file path at particular
#file location
tk_image=PhotoImage(file="tomato.png")

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def countdown(count):
    count_min=math.floor(count/60)

    count_sec=count%60
    if count_sec<10:
        count_sec=f"0{count_sec}"

    canvas.itemconfig(timer_text,text=f"{count_min}:{count_sec}")

    if count>0:
        global timer
        timer=window.after(1000,countdown,count-1)
    else:
        click_start()
        mark=""
        work_session=math.floor(reps/2)
        for _ in range(work_session):
            mark+="✔️"
            checkmark_label.config(text=mark)

#Canvas class allows to add on thing on top of other
canvas=Canvas(width=200,height=224, bg=YELLOW ,highlightthickness=0)
canvas.create_image(100,112,image=tk_image)

timer_text=canvas.create_text(103,128,text="00:00",fill="white",font=(FONT_NAME,15,"bold"))
canvas.grid(column=2,row=2)




start_button=Button(text="Start",height=1,width=3,command=click_start)
start_button.config(padx=10,pady=10)
start_button.grid(column=1,row=3)

#creating checkmark to check the number of pamdoras earned
checkmark_label=Label(fg=GREEN,bg=YELLOW)
checkmark_label.grid(column=2,row=3)


reset_button=Button(text="Reset",height=1,width=3,command=reset_timer)
reset_button.config(padx=10,pady=10)
reset_button.grid(column=3,row=3)


window.mainloop()