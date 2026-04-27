from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import webbrowser


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x600+300+100")
        self.root.title("Developer Information")
        self.root.configure(bg="#f5f5f5")  # Light background

        # Title Label
        title_lbl = Label(self.root, text="OUR DEVELOPERS", font=("Helvetica", 26, "bold"), bg="#f5f5f5", fg="#1e3a8a")
        title_lbl.pack(pady=30)

        # Developer Info Frame
        dev_info_frame = Frame(self.root, bg="#f5f5f5")
        dev_info_frame.pack(pady=10)

        # Common Image for all developers
        common_img = Image.open(r"D:/python program/face recognization system/imgages1/two.png")  # Common image for all
        common_img = common_img.resize((150, 150), Image.LANCZOS)
        self.common_img = ImageTk.PhotoImage(common_img)

        # Developer 1: Parth (Frontend)
        parth_img_lbl = Label(dev_info_frame, image=self.common_img, bg="#f5f5f5")
        parth_img_lbl.grid(row=0, column=0, padx=30)

        parth_name = Label(dev_info_frame, text="Parth", font=("Helvetica", 18, "bold"), bg="#f5f5f5", fg="#333333")
        parth_name.grid(row=1, column=0)

        parth_role = Label(dev_info_frame, text="Frontend Developer", font=("Helvetica", 14), bg="#f5f5f5", fg="#555555")
        parth_role.grid(row=2, column=0)

        parth_linkedin = Label(dev_info_frame, text="LinkedIn", font=("Helvetica", 12, "underline"), fg="#1e3a8a", bg="#f5f5f5", cursor="hand2")
        parth_linkedin.grid(row=3, column=0)
        parth_linkedin.bind("<Button-1>", lambda e: self.open_link("https://www.linkedin.com/in/fakeparth"))

        parth_github = Label(dev_info_frame, text="GitHub", font=("Helvetica", 12, "underline"), fg="#333333", bg="#f5f5f5", cursor="hand2")
        parth_github.grid(row=4, column=0)
        parth_github.bind("<Button-1>", lambda e: self.open_link("https://github.com/fakeparth"))

        # Developer 2: Sahil (Backend)
        parth2_img_lbl = Label(dev_info_frame, image=self.common_img, bg="#f5f5f5")
        parth2_img_lbl.grid(row=0, column=1, padx=30)

        parth2_name = Label(dev_info_frame, text="Sahil", font=("Helvetica", 18, "bold"), bg="#f5f5f5", fg="#333333")
        parth2_name.grid(row=1, column=1)

        parth2_role = Label(dev_info_frame, text="Backend Developer", font=("Helvetica", 14), bg="#f5f5f5", fg="#555555")
        parth2_role.grid(row=2, column=1)

        parth2_linkedin = Label(dev_info_frame, text="LinkedIn", font=("Helvetica", 12, "underline"), fg="#1e3a8a", bg="#f5f5f5", cursor="hand2")
        parth2_linkedin.grid(row=3, column=1)
        parth2_linkedin.bind("<Button-1>", lambda e: self.open_link("https://www.linkedin.com/in/fakeparth2"))

        parth2_github = Label(dev_info_frame, text="GitHub", font=("Helvetica", 12, "underline"), fg="#333333", bg="#f5f5f5", cursor="hand2")
        parth2_github.grid(row=4, column=1)
        parth2_github.bind("<Button-1>", lambda e: self.open_link("https://github.com/fakeparth2"))

        # Developer 3: Rohit (Full Stack)
        rohit_img_lbl = Label(dev_info_frame, image=self.common_img, bg="#f5f5f5")
        rohit_img_lbl.grid(row=0, column=2, padx=30)

        rohit_name = Label(dev_info_frame, text="Rohit", font=("Helvetica", 18, "bold"), bg="#f5f5f5", fg="#333333")
        rohit_name.grid(row=1, column=2)

        rohit_role = Label(dev_info_frame, text="Full Stack Developer", font=("Helvetica", 14), bg="#f5f5f5", fg="#555555")
        rohit_role.grid(row=2, column=2)

        rohit_linkedin = Label(dev_info_frame, text="LinkedIn", font=("Helvetica", 12, "underline"), fg="#1e3a8a", bg="#f5f5f5", cursor="hand2")
        rohit_linkedin.grid(row=3, column=2)
        rohit_linkedin.bind("<Button-1>", lambda e: self.open_link("https://www.linkedin.com/in/fakerohit"))

        rohit_github = Label(dev_info_frame, text="GitHub", font=("Helvetica", 12, "underline"), fg="#333333", bg="#f5f5f5", cursor="hand2")
        rohit_github.grid(row=4, column=2)
        rohit_github.bind("<Button-1>", lambda e: self.open_link("https://github.com/fakerohit"))

        # Developer 4: Kirtiman (Frontend)
        kirtiman_img_lbl = Label(dev_info_frame, image=self.common_img, bg="#f5f5f5")
        kirtiman_img_lbl.grid(row=0, column=3, padx=30)

        kirtiman_name = Label(dev_info_frame, text="Kirtiman", font=("Helvetica", 18, "bold"), bg="#f5f5f5", fg="#333333")
        kirtiman_name.grid(row=1, column=3)

        kirtiman_role = Label(dev_info_frame, text="Frontend Developer", font=("Helvetica", 14), bg="#f5f5f5", fg="#555555")
        kirtiman_role.grid(row=2, column=3)

        kirtiman_linkedin = Label(dev_info_frame, text="LinkedIn", font=("Helvetica", 12, "underline"), fg="#1e3a8a", bg="#f5f5f5", cursor="hand2")
        kirtiman_linkedin.grid(row=3, column=3)
        kirtiman_linkedin.bind("<Button-1>", lambda e: self.open_link("https://www.linkedin.com/in/fakekirtiman"))

        kirtiman_github = Label(dev_info_frame, text="GitHub", font=("Helvetica", 12, "underline"), fg="#333333", bg="#f5f5f5", cursor="hand2")
        kirtiman_github.grid(row=4, column=3)
        kirtiman_github.bind("<Button-1>", lambda e: self.open_link("https://github.com/fakekirtiman"))

        # Close Button with hover effect
        self.close_btn = Button(self.root, text="Close", command=self.root.quit, font=("Helvetica", 16, "bold"), bg="#1e3a8a", fg="white", activebackground="#2563eb", activeforeground="white", cursor="hand2", bd=0, relief=FLAT)
        self.close_btn.pack(pady=40, ipadx=20, ipady=10)

        self.close_btn.bind("<Enter>", lambda e: self.close_btn.config(bg="#2563eb"))
        self.close_btn.bind("<Leave>", lambda e: self.close_btn.config(bg="#1e3a8a"))

    # Function to open links
    def open_link(self, url):
        webbrowser.open(url)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()
