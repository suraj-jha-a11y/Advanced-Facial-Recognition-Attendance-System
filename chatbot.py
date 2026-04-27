from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk # pip install pillow


class ChatBot:
    def __init__(self,root):
        self.root=root
        self.root.title("ChatBot")
        self.root.geometry("730x620+0+0")
        self.root.bind('<Return>',self.enter_func)


        main_frame=Frame(self.root,bd=4,bg='powder blue',width=610)
        main_frame.pack()


        img_chat=Image.open('cat.png')
        img_chat=img_chat.resize((200,70),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img_chat)

        Title_lable=Label(main_frame,bd=3,relief=RAISED,anchor='nw',width=730,compound=LEFT,image=self.photoimg,text='CAT BOT',font=('arial',30,'bold'),fg='green',bg='white')
        Title_lable.pack(side=TOP)

        self.scroll_y=ttk.Scrollbar(main_frame,orient=VERTICAL)
        self.text=Text(main_frame,width=65,height=20,bd=3,relief=RAISED,font=('arial',14),yscrollcommand=self.scroll_y.set)
        self.scroll_y.pack(side=RIGHT,fill=Y)
        self.text.pack()


        btn_frame=Frame(self.root,bd=4,bg='white',width=730)
        btn_frame.pack()

        label_1=Label(btn_frame,text="Type Something",font=('arial',14,'bold'),fg='green',bg='white')
        label_1.grid(row=0,column=0,padx=5,sticky=W)


        self.entry=StringVar()
        self.entry1=ttk.Entry(btn_frame,textvariable=self.entry,width=40,font=('times new roman',16,'bold'))
        self.entry1.grid(row=0,column=1,padx=5,sticky=W)

        self.send=Button(btn_frame,text="Meow!!",command=self.send,font=('arial',15,'bold'),width=8,bg='green')
        self.send.grid(row=0,column=2,padx=5,sticky=W)

        self.clear=Button(btn_frame,text="Clear Data",command=self.clear,font=('arial',15,'bold'),width=8,bg='red',fg='white')
        self.clear.grid(row=1,column=0,padx=5,sticky=W)

        self.msg=''
        self.label_11=Label(btn_frame,text=self.msg,font=('arial',14,'bold'),fg='red',bg='white')
        self.label_11.grid(row=1,column=1,padx=5,sticky=W)


    # =======================function declaration====================================

    def enter_func(self,event):
        self.send.invoke()
        self.entry.set('')

    def clear(self):
        self.text.delete('1.0',END)
        self.entry.set('')    



    def send(self):
        send='\t\t\t'+'You: '+self.entry.get()
        self.text.insert(END,'\n'+send)
        self.text.yview(END)

        if(self.entry.get()==''):
            self.msg='Please enter some input'
            self.label_11.config(text=self.msg,fg='red')

        else:
            self.msg=''
            self.label_11.config(text=self.msg,fg='red')

        if(self.entry.get()=="hello"):
            self.text.insert(END,"\n\n"+"Bot: Hi")

        elif(self.entry.get()=="hi"):
            self.text.insert(END,"\n\n"+"Bot: Hi")    

        elif(self.entry.get()=="How are you"):
            self.text.insert(END,"\n\n"+"Bot: I am fine, and you?")

        elif(self.entry.get()=="Fine"):
            self.text.insert(END,"\n\n"+"Bot: Great")                    

        elif(self.entry.get()=="Fantastic"):
            self.text.insert(END,"\n\n"+"Bot: Nice to Hear")

        elif(self.entry.get()=="Who created you"):
            self.text.insert(END,"\n\n"+"Bot: Rohit Gupta and Parth Haldankar")

        elif(self.entry.get()=="What is your name"):
            self.text.insert(END,"\n\n"+"Bot: My name is Cala The Cat")

        elif(self.entry.get()=="Can you speak Marathi"):
            self.text.insert(END,"\n\n"+"Bot: No, I am still learning")

        elif(self.entry.get()=="bye"):
            self.text.insert(END,"\n\n"+"Bot: Thanks for chatting, see you soon")

        elif(self.entry.get()=="What is face recognition"):
            self.text.insert(END,"\n\n"+"Bot: A face recognition attendance system uses \nbiometric technology and AI to automatically identify\n and verify individuals based on their\n facial features, ensuring accurate and \nreliable attendance tracking")

        elif(self.entry.get()=="What is a chatbot"):
            self.text.insert(END,"\n\n"+"Bot: A chatbot is a computer program that \nsimulates human conversation with a user.\n Chatbots can be used to answer questions,\n provide information, or perform tasks.")                        

        elif(self.entry.get().lower() == "how does face recognition attendance system work"):
            self.text.insert(END, "\n\n" + "Bot: A face recognition attendance system captures an image of a person's face, extracts unique facial features, and compares them with stored data to mark attendance automatically.")

        elif(self.entry.get().lower() == "what are the benefits of face recognition attendance system"):
            self.text.insert(END, "\n\n" + "Bot: Benefits include accuracy, security, time efficiency, contactless verification, and prevention of proxy attendance.")

        elif(self.entry.get().lower() == "is face recognition attendance system safe"):
            self.text.insert(END, "\n\n" + "Bot: Yes, it is safe when using encrypted data storage and secure algorithms. However, privacy concerns should be considered.")

        elif(self.entry.get().lower() == "can face recognition work in low light"):
            self.text.insert(END, "\n\n" + "Bot: Some advanced face recognition systems use infrared cameras and AI enhancements to work in low-light conditions.")

        elif(self.entry.get().lower() == "does face mask affect face recognition attendance system"):
            self.text.insert(END, "\n\n" + "Bot: Yes, wearing a face mask can reduce accuracy. However, modern systems use AI-based models to recognize partially covered faces.")

        elif(self.entry.get().lower() == "can face recognition be fooled by a photo"):
            self.text.insert(END, "\n\n" + "Bot: Basic systems may be fooled, but advanced ones use 3D depth sensing and liveness detection to prevent spoofing.")

        elif(self.entry.get().lower() == "what are the limitations of face recognition attendance system"):
            self.text.insert(END, "\n\n" + "Bot: Limitations include accuracy issues in low-light, privacy concerns, high implementation costs, and potential bias in recognition.")

        elif(self.entry.get().lower() == "what are the applications of face recognition technology"):
            self.text.insert(END, "\n\n" + "Bot: Face recognition is used in attendance tracking, security access control, banking, law enforcement, and personalized marketing.")

        elif(self.entry.get().lower() == "how accurate is face recognition for attendance"):
            self.text.insert(END, "\n\n" + "Bot: Accuracy depends on factors like image quality, lighting, and algorithms. Advanced AI-based systems achieve over 99% accuracy.")

        elif(self.entry.get().lower() == "is face recognition better than fingerprint attendance system"):
            self.text.insert(END, "\n\n" + "Bot: Yes, face recognition is more hygienic (contactless) and faster, but fingerprint systems are sometimes more accurate in controlled environments.")

        elif(self.entry.get().lower() == "how is data stored in a face recognition system"):
            self.text.insert(END, "\n\n" + "Bot: Facial data is stored as mathematical representations (feature vectors) rather than actual images to ensure security.")

        elif(self.entry.get().lower() == "can face recognition be used for employee attendance"):
            self.text.insert(END, "\n\n" + "Bot: Yes, many companies use face recognition to automate employee attendance and eliminate manual entry errors.")

        elif(self.entry.get().lower() == "does face recognition work with twins"):
            self.text.insert(END, "\n\n" + "Bot: Identical twins may confuse basic face recognition systems, but advanced models analyze micro-expressions and unique facial details to differentiate them.")

        elif(self.entry.get().lower() == "what industries use face recognition attendance system"):
            self.text.insert(END, "\n\n" + "Bot: It is used in schools, offices, hospitals, factories, airports, and government institutions.")

        elif(self.entry.get().lower() == "what is liveness detection in face recognition"):
            self.text.insert(END, "\n\n" + "Bot: Liveness detection is a security feature that ensures a real person is present by detecting eye movement, blinking, or 3D depth.")

        elif(self.entry.get().lower() == "can face recognition work with different hairstyles or glasses"):
            self.text.insert(END, "\n\n" + "Bot: Yes, modern systems can recognize faces despite changes in hairstyles, glasses, or minor facial hair differences.")

        elif(self.entry.get().lower() == "how much does a face recognition attendance system cost"):
            self.text.insert(END, "\n\n" + "Bot: The cost varies based on features, hardware, and scale. Basic systems may start at $500, while enterprise solutions can cost thousands.")

        elif(self.entry.get().lower() == "what is the future of face recognition attendance systems"):
            self.text.insert(END, "\n\n" + "Bot: Future advancements will improve accuracy, real-time processing, AI-powered fraud detection, and better integration with smart devices.")

        elif(self.entry.get().lower() == "can face recognition be integrated with access control systems"):
            self.text.insert(END, "\n\n" + "Bot: Yes, face recognition can be linked to door access control, security checkpoints, and time-tracking systems for better automation.")

        else:
            self.text.insert(END,"\n\n"+"Bot: Sorry I did not get it")


if __name__=='__main__':
    root=Tk()
    obj=ChatBot(root)
    root.mainloop()
