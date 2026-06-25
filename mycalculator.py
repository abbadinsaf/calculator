from tkinter import *

root = Tk()
root.maxsize(200,210)
root.minsize(200,210)
root.title('Calculator')

inp = Entry(root,width=30,borderwidth=3,relief=RIDGE)
inp.grid(row=0,column=0,columnspan=4)

def result():
    res=inp.get()
    if res == '':
        inp.insert("end","error")
    else:
        res = eval(res)
        inp.delete(0,"end")
        inp.insert("end",res)

nine = Button(root,text='9',width=3,relief=RIDGE,command=lambda:inp.insert("end","9"))
eight= Button(root,text='8',width=3,relief=RIDGE,command=lambda:inp.insert("end","8"))
seven= Button(root,text='7',width=3,relief=RIDGE,command=lambda:inp.insert("end","7"))
six = Button(root,text='6',width=3,relief=RIDGE,command=lambda:inp.insert("end","6"))
five= Button(root,text='5',width=3,relief=RIDGE,command=lambda:inp.insert("end","5"))
four= Button(root,text='4',width=3,relief=RIDGE,command=lambda:inp.insert("end","4"))
three= Button(root,text='3',width=3,relief=RIDGE,command=lambda:inp.insert("end","3"))
two= Button(root,text='2',width=3,relief=RIDGE,command=lambda:inp.insert("end","2"))
one= Button(root,text='1',width=3,relief=RIDGE,command=lambda:inp.insert("end","1"))
zero = Button(root,text='0',width=3,relief=RIDGE,command=lambda:inp.insert("end","0"))
double_zero = Button(root,text='00',width=3,relief=RIDGE,command=lambda:inp.insert("end","00"))
point = Button(root,text='.',width=3,relief=RIDGE,command=lambda:inp.insert("end","."))

c = Button(root,text='C',width=3,background='gray',relief=RIDGE,command=lambda:inp.delete(0,"end"))
plus= Button(root,text='+',width=3,background='gray',relief=RIDGE,command=lambda:inp.insert("end","+"))
minus= Button(root,text='-',width=3,background='gray',relief=RIDGE,command=lambda:inp.insert("end","-"))
multi = Button(root,text='*',width=3,background='gray',relief=RIDGE,command=lambda:inp.insert("end","*"))
devide = Button(root,text='/',width=3,background='gray',relief=RIDGE,command=lambda:inp.insert("end","/"))
equal = Button(root,text='=',width=20,background='gray',relief=RIDGE,command=result)

devide.grid(row=5,column=3,padx=2,pady=5)
equal.grid(row=5,column=0,columnspan=3,padx=2,pady=5)

numbers =[zero,double_zero,point,multi]
i=0
for number in numbers:
    number.grid(row=4,column=i,padx=2,pady=5)
    i+=1

numbers =[one,two,three,minus]
i=0
for number in numbers:
    number.grid(row=3,column=i,padx=2,pady=5)
    i+=1

numbers =[four,five,six,plus]
i=0
for number in numbers:
    number.grid(row=2,column=i,padx=2,pady=5)
    i+=1

numbers =[seven,eight,nine,c]
i=0
for number in numbers:
    number.grid(row=1,column=i,padx=2,pady=5)
    i+=1

root.mainloop()