import tkinter
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from time import strftime
from datetime import datetime
import os
from student import student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help
from chatbot import ChatBot

class FaceRecognitionSystem:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#e6f2ff")

        # Header
        header_lbl = Label(self.root, text="FACE RECOGNITION ATTENDANCE SYSTEM",
                           font=("Arial", 30, "bold"), bg="#004c99", fg="white", pady=10)
        header_lbl.pack(side=TOP, fill=X)

        # Footer
        footer_lbl = Label(self.root, text="Developed by [Oxyton] | Contact: [Oxyton123@gmail.com]",
                           font=("Arial", 12, "bold"), bg="#004c99", fg="white", pady=5)
        footer_lbl.pack(side=BOTTOM, fill=X)

        # Button Frame with padding
        btn_frame = Frame(self.root, bg="#e6f2ff")
        btn_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        # Time
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000, time)

        lbl = Label(header_lbl, font = ('times new roman',14,'bold'),background = 'white',foreground='red')
        lbl.place(x=0,y=0,width=110,height=50)
        time()    

        # Define button details (text, command)
        buttons = [
            ("Student Details", self.student_details),
            ("Face Detector", self.face_data),
            ("Attendance", self.attendance_data),
            ("C(h)at Bot", self.chatbot),
            ("Train Data", self.train_data),
            ("Photo Face", self.open_img),
            ("Developer", self.developer_data),
            ("Exit", self.iExit)
        ]

        # Hover effects
        def on_enter(e):
            e.widget["bg"] = "#0055cc"
            e.widget["relief"] = "raised"

        def on_leave(e):
            e.widget["bg"] = "#004c99"
            e.widget["relief"] = "flat"

        # Create buttons dynamically
        for i, (text, command) in enumerate(buttons):
            btn = Button(btn_frame, text=text, command=command, cursor="hand2", font=("Arial", 14, "bold"),
                         bg="#004c99", fg="white", bd=3, activebackground="#003366", width=20, height=2,
                         relief="flat", highlightthickness=0)
            btn.grid(row=i // 2, column=i % 2, padx=20, pady=15, sticky="nsew")
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

    def open_img(self):
        os.startfile("data")

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def chatbot(self):
        self.new_window = Toplevel(self.root)
        self.app = ChatBot(self.new_window)    

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure to exit this project",parent=self.root)
        if self.iExit >0:
            self.root.destroy()
        else:
            return                

if __name__ == "__main__":
    root = Tk()
    obj = FaceRecognitionSystem(root)
    root.mainloop()
