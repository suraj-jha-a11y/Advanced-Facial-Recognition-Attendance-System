from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x500+300+100")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#e0f7fa")  # Light blue background

        # Title
        title_lbl = Label(self.root, text="FACE RECOGNITION SYSTEM", font=("Helvetica", 24, "bold"), bg="#e0f7fa", fg="#0077b6")
        title_lbl.pack(pady=20)

        # Button with hover effect
        self.recog_btn = Button(self.root, text="Start Face Recognition", font=("Helvetica", 16, "bold"), bg="#0077b6", fg="white", activebackground="#0096c7", activeforeground="white", command=self.face_recog, relief=FLAT, bd=0)
        self.recog_btn.pack(pady=40, ipadx=20, ipady=10)

        self.recog_btn.bind("<Enter>", lambda e: self.recog_btn.config(bg="#0096c7"))
        self.recog_btn.bind("<Leave>", lambda e: self.recog_btn.config(bg="#0077b6"))

    def mark_attendance(self, i, r, n, d):
        with open("rohit.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split(",")
                name_list.append(entry[0])
            if (i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = max(0, min(100, int(100 * (1 - predict / 300))))

                conn = mysql.connector.connect(host="localhost", username="root", password="Test@123", database="face_recognizer")
                my_cursor = conn.cursor()

                my_cursor.execute("select Name from student where Student_id=" + str(id))
                n = "+".join(my_cursor.fetchone())

                my_cursor.execute("select Roll from student where Student_id=" + str(id))
                r = "+".join(my_cursor.fetchone())

                my_cursor.execute("select Dep from student where Student_id=" + str(id))
                d = "+".join(my_cursor.fetchone())

                my_cursor.execute("select Student_id from student where Student_id=" + str(id))
                i = "+".join(my_cursor.fetchone())

                if confidence > 81:
                    cv2.putText(img, f"ID:{i}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Roll:{r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name:{n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Department:{d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    self.mark_attendance(i, r, n, d)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

                coord = [x, y, w, y]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break
        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
