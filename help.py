from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Help:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("")

        title_lbl=Label(self.root,text="HELP DESK",font=("times new roman",35,"bold"),bg="white",fg="redblue")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        img_top=Image.open("D:/python program/face recognization system/imgages1/two.jpg")
        img_top=img_top.resize((1530,720),Image.Resampling.HAMMING)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=1530,height=720)

        dev_label=Label(f_lbl,text="Email: rohit.h.gupta@slrtce.in",font=("times new roman",20,"bold"),bg="white")
        dev_label.place(x=550,y=220)








if __name__ == "__main__":
    root=Tk()
    obj=Help(root)
    root.mainloop()        