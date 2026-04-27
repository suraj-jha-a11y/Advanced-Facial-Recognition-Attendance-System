from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
import os
import csv
from tkinter import filedialog

mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # ===============Variables=====================
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()

        # Title Label
        title_lbl = Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM", font=("Helvetica", 35, "bold"),
                          bg="#004c99", fg="white", pady=10)
        title_lbl.pack(fill=X)

        # Main Frame
        main_frame = Frame(self.root, bd=2, bg="white", relief=RIDGE)
        main_frame.place(x=20, y=100, width=1480, height=600)

        # Left Frame - Student Attendance Form
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details",
                                font=("Helvetica", 12, "bold"), fg="#1C1C1C")
        left_frame.place(x=10, y=10, width=760, height=580)

        left_inside_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        left_inside_frame.place(x=0, y=135, width=740, height=370)

        # Labels and Entries
        entries = [
            ("AttendanceID:", self.var_atten_id),
            ("Roll No:", self.var_atten_roll),
            ("Name:", self.var_atten_name),
            ("Department:", self.var_atten_dep),
            ("Time:", self.var_atten_time),
            ("Date:", self.var_atten_date)
        ]

        for i, (label, var) in enumerate(entries):
            Label(left_inside_frame, text=label, font=("Helvetica", 12, "bold"), bg="white").grid(row=i, column=0, padx=10, pady=8, sticky=W)
            ttk.Entry(left_inside_frame, width=22, textvariable=var, font=("Helvetica", 12)).grid(row=i, column=1, pady=8, padx=5)

        # Attendance Status Combobox
        Label(left_inside_frame, text="Att. Status", font=("Helvetica", 12, "bold"), bg="white").grid(row=6, column=0, padx=10, pady=8, sticky=W)
        self.attendance_status = ttk.Combobox(left_inside_frame, width=20, textvariable=self.var_atten_attendance,
                                              font=("Helvetica", 12), state="readonly")
        self.attendance_status["values"] = ("Status", "Present", "Absent")
        self.attendance_status.current(0)
        self.attendance_status.grid(row=6, column=1, pady=8, padx=5)

        # Button Frame
        btn_frame = Frame(left_inside_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=5, y=300, width=720, height=50)

        buttons = [
            ("Import CSV", self.importCsv),
            ("Export CSV", self.exportCsv),
            ("Update", None),
            ("Reset", self.reset_data)
        ]

        for i, (text, command) in enumerate(buttons):
            Button(btn_frame, text=text, command=command, width=17, font=("Helvetica", 11, "bold"),
                   bg="#004c99", fg="white").grid(row=0, column=i, padx=10, pady=10)

        # Right Frame - Attendance Table
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details",
                                 font=("Helvetica", 12, "bold"), fg="#1C1C1C")
        right_frame.place(x=780, y=10, width=680, height=580)

        table_frame = Frame(right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=10, y=10, width=660, height=520)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(table_frame, column=(
            "id", "roll", "name", "department", "time", "date", "attendance"),
            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id", text="Attendance ID")
        self.AttendanceReportTable.heading("roll", text="Roll")
        self.AttendanceReportTable.heading("name", text="Name")
        self.AttendanceReportTable.heading("department", text="Department")
        self.AttendanceReportTable.heading("time", text="Time")
        self.AttendanceReportTable.heading("date", text="Date")
        self.AttendanceReportTable.heading("attendance", text="Attendance")
        self.AttendanceReportTable["show"] = "headings"

        for col in ["id", "roll", "name", "department", "time", "date", "attendance"]:
            self.AttendanceReportTable.column(col, width=100)

        self.AttendanceReportTable.pack(fill=BOTH, expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)

    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",
                                         filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV",
                                               filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export", f"Your data exported to {os.path.basename(fln)} successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        rows = content['values']
        if rows:
            self.var_atten_id.set(rows[0])
            self.var_atten_roll.set(rows[1])
            self.var_atten_name.set(rows[2])
            self.var_atten_dep.set(rows[3])
            self.var_atten_time.set(rows[4])
            self.var_atten_date.set(rows[5])
            self.var_atten_attendance.set(rows[6])

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
