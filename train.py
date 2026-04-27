from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x500+300+100")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#e0f7fa")  # Light blue background

        # Title
        title_lbl = Label(self.root, text="TRAIN DATASET", font=("Helvetica", 26, "bold"), bg="#e0f7fa", fg="#0077b6")
        title_lbl.pack(pady=30)

        # Train Button
        self.train_btn = Button(self.root, text="Train Data", command=self.train_classifier,
                                font=("Helvetica", 18, "bold"), bg="#0077b6", fg="white",
                                activebackground="#0096c7", activeforeground="white",
                                cursor="hand2", bd=0, relief=FLAT)
        self.train_btn.pack(pady=60, ipadx=30, ipady=10)

        self.train_btn.bind("<Enter>", lambda e: self.train_btn.config(bg="#0096c7"))
        self.train_btn.bind("<Leave>", lambda e: self.train_btn.config(bg="#0077b6"))

    def train_classifier(self):
        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L')  # Gray Scale Image
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1) == 13
        ids = np.array(ids)

        # Train the classifier and save
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!")


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
