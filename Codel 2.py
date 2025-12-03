import tkinter as tk
import random

# idk globals are easier sorry
min_num=0; max_num=0
score=0; qnum=0
tries=1

def setLvl(l):
    #difficulty lol
    global min_num,max_num
    if l==1: min_num, max_num = 1,9
    elif l==2: min_num,max_num = 10,99
    else: min_num,max_num=1000,9999

    # bye buttons
    easyBtn.pack_forget(); midBtn.pack_forget(); hardBtn.pack_forget()
    start()

def start():
    global score,qnum
    score=0;qnum=0   # reset stuff
    entry.pack()
    subBtn.pack()
    makeQ()

def makeQ():
    global a,b,op,tries
    tries=1
    a=random.randint(min_num,max_num)
    b=random.randint(min_num,max_num)
    op=random.choice(["+","-"])  # op thing
    qLbl.config(text=str(a)+" "+op+" "+str(b)+" =")
    entry.delete(0,tk.END)

def check():
    global score,qnum,tries
    try:
        u=int(entry.get())
    except:
        fbLbl.config(text="number plz")
        return

    real = a+b if op=="+" else a-b

    if u==real:
        if tries==1: score+=10
        else: score+=5
        fbLbl.config(text="ok good")
        nxt()
    else:
        if tries==1:
            fbLbl.config(text="nope try again ?????")
            tries=2
        else:
            fbLbl.config(text="wrong lol ans="+str(real))
            nxt()

def nxt():
    global qnum
    qnum+=1
    if qnum==10:
        end()
    else:
        makeQ()

def end():
    entry.pack_forget(); subBtn.pack_forget()
    # grades ig
    if score>=90:g="A+"
    elif score>=80:g="A"
    elif score>=70:g="B"
    elif score>=60:g="C"
    else:g="D"
    fbLbl.config(text="score:"+str(score)+"/100\ngrade:"+g)
    again.pack()

def againFun():
    again.pack_forget()
    start()

root=tk.Tk()
root.title("quiz or whatever")

tk.Label(root,text="difficulty??",font=("Arial",13)).pack()

#buttons idc
easyBtn=tk.Button(root,text="easy",command=lambda:setLvl(1))
midBtn=tk.Button(root,text="medium",command=lambda:setLvl(2))
hardBtn=tk.Button(root,text="hard",command=lambda:setLvl(3))
easyBtn.pack(); midBtn.pack(); hardBtn.pack()

qLbl=tk.Label(root,font=("Arial",16))
qLbl.pack(pady=10)

entry=tk.Entry(root,font=("Arial",14))
subBtn=tk.Button(root,text="ok",command=check)

fbLbl=tk.Label(root,font=("Arial",12))
fbLbl.pack(pady=10)

again=tk.Button(root,text="again??",command=againFun)

root.mainloop()
