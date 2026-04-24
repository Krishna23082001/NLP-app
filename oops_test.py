from tkinter import *
from mydb import MyDatabase
from tkinter import messagebox
from myapi import API
class NLPcould:
  def __init__(self):
    #creat database object
    self.dbo=MyDatabase()
    #creat api object
    self.api=API()
    self.root=Tk()
    self.root.geometry('350x600')
    self.root.configure(bg='red')
    self.root.title("NLPAPP")
    self.login_gui()
    self.root.mainloop()
    # self.root.iconbitmap('C:\Users\KRISHNA\Documents\Untitled-1 copy1.jpg')

  def login_gui(self):
    self.clear()
    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')

    level1=Label(self.root,text='Enter Email',bg='red',fg='white')
    level1.pack() #we need to tell th etk class that this label show in gui( 2 types 1. pack() 2. greed()) pack is more inteligent than greed

    self.email_entry=Entry(self.root,width=50)
    self.email_entry.pack(pady=(10,10),ipady=(3))#increse hight this way only

    level2=Label(self.root,text='Enter password',bg='red',fg='white')
    level2.pack()

    self.password_entry=Entry(self.root,width=50,show='*')# show=' ' -> mandatary for password show
    self.password_entry.pack(pady=(10,10),ipady=(3)) # ipady=() -> internal pad y direction this is only method to increse hight in tk class

    log_butt=Button(self.root,text='Log in',fg='black',width='30',command=self.log_in)
    log_butt.pack(pady=(10,10))

    sing_butt=Button(self.root,text='Sing up',fg='black',command=self.register_gui)
    sing_butt.pack(pady=(10,10),padx=(3,200))

    exit_button = Button(self.root, text="Exit", command=self.root.destroy)
    exit_button.pack()

  def register_gui(self):
    self.clear()

    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')
    
    level1=Label(self.root,text='Enter Name',bg='red',fg='white')
    level1.pack()

    self.name_entry=Entry(self.root,width=50)
    self.name_entry.pack(pady=(10,10),ipady=(3))
     
    level2=Label(self.root,text='Enter Email',bg='red',fg='white')
    level2.pack()

    self.email_entry=Entry(self.root,width=50)
    self.email_entry.pack(pady=(10,10),ipady=(3))#increse hight this way only

    level3=Label(self.root,text='Enter password',bg='red',fg='white')
    level3.pack()

    self.password_entry=Entry(self.root,width=50,show='*')#mandatary for password show
    self.password_entry.pack(pady=(10,10),ipady=(3))

    regis_butt=Button(self.root,text='Register',fg='black',width='30',command=self.perform_regis)
    regis_butt.pack(pady=(10,10))

    login_butt=Button(self.root,text='Log in',fg='black',command=self.login_gui)
    login_butt.pack(pady=(10,10),padx=(3,200))

    exit_button = Button(self.root, text="Exit", command=self.root.destroy)
    exit_button.pack()

  def clear(self):
    #for next gui you need to clear old gui page
    for i in self.root.pack_slaves():
      i.destroy() # we need this multiple time so we are make this seperate fuction
  
  def perform_regis(self):
    #fetch data
    name= self.name_entry.get()
    email=self.email_entry.get()
    password=self.password_entry.get()
    respons=self.dbo.add_data(name,email,password)
    if respons:
      messagebox.showinfo('Sussesfull','Your Registration Done')
    else:
      messagebox.showinfo('alrady exixts','Try another email')
  def log_in(self):
    email=self.email_entry.get()
    password=self.password_entry.get()
    respons=self.dbo.search(email,password)
    if respons:
      messagebox.showinfo('Sussesfull','log in Done')
      self.option_gui()
    else:
      messagebox.showinfo('error','wrong email')

  def option_gui(self):
    self.clear()

    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')

    NER_butt=Button(self.root,text='Chat With AI',fg='black',width='30', command=self.Chatbot)
    NER_butt.pack(pady=(10,10))

    sentiment_butt=Button(self.root,text='SENTIMENT',fg='black',width='30', command=self.sentiment)
    sentiment_butt.pack(pady=(10,10))

    emotion_butt=Button(self.root,text='Grammar and Spelling Correction',fg='black',width='30', command=self.Grammar_Spelling)
    emotion_butt.pack(pady=(10,10))

    logout_butt=Button(self.root,text='Log in',fg='black',command=self.login_gui)
    logout_butt.pack(pady=(10,10))

  def Chatbot(self):
    self.clear()

    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')

    level1=Label(self.root,text='Tell Me What Is Your Problem',bg='red',fg='white')
    level1.pack()

    self.Chat_input=Entry(self.root,width=50)
    self.Chat_input.pack(pady=(10,10),ipady=(5))

    analyasis_butt=Button(self.root,text='Submit',fg='black',command=self.Chatbot_result)
    analyasis_butt.pack(pady=(10,10))

    self.Chat_result=Label(self.root,text='',bg='red',fg='white')
    self.Chat_result.pack(pady=(10,10))

    back_butt=Button(self.root,text='Back',fg='black', command=self.option_gui)
    back_butt.pack(pady=(10,10))
  def Chatbot_result(self):
    text=self.Chat_input.get()
    result=self.api.Chatbot_Analysis(text)
    L=[]
    for i in result['history']:
      L.append(i['response'])
    recive=L[-1]
    self.Chat_result['text']=recive
  def sentiment(self):
    self.clear()

    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')

    level1=Label(self.root,text='Sentiment Analyasis',bg='red',fg='white')
    level1.pack()

    self.Sentiment_input=Entry(self.root,width=50)
    self.Sentiment_input.pack(pady=(10,10),ipady=(3))

    analyasis_butt=Button(self.root,text='Analyasis',fg='black', command=self.option_Sentiment_Analysis)
    analyasis_butt.pack(pady=(10,10))

    self.Sentiment_Result=Label(self.root,text='',bg='red',fg='white')
    self.Sentiment_Result.pack(pady=(10,10))

    back_butt=Button(self.root,text='Back',fg='black', command=self.option_gui)
    back_butt.pack(pady=(10,10))
  def option_Sentiment_Analysis(self):
    text=self.Sentiment_input.get()
    result=self.api.Sentiment_Analysis(text)
    #Labels Sorting
    L=[]
    for i in result['scored_labels']:
        L.append(i['score'])
    index=sorted(list(enumerate(L)),key=lambda x:x[1],reverse=True)[0][0]
    txt=result['scored_labels'][index]['label']

    self.Sentiment_Result['text']=txt
    
  def Grammar_Spelling(self):
    self.clear()

    heading=Label(self.root, text='My App')
    heading.pack(pady=(100,100))
    heading.configure(font=('verdana',24,'bold'),bg='red',fg='White')

    level1=Label(self.root,text='Grammar and Spelling Correction',bg='red',fg='white')
    level1.pack()

    self.Grammar_input=Entry(self.root,width=50)
    self.Grammar_input.pack(pady=(10,10),ipady=(3))

    analyasis_butt=Button(self.root,text='Analyasis',fg='black',command=self.Grammer_result)
    analyasis_butt.pack(pady=(10,10))

    self.Grammer_Result=Label(self.root,text='h',bg='red',fg='white')
    self.Grammer_Result.pack(pady=(10,10))

    back_butt=Button(self.root,text='Back',fg='black', command=self.option_gui)
    back_butt.pack(pady=(10,10))
  def Grammer_result(self):
    text=self.Grammar_input.get()
    revive=self.api.gs_corection(text)
    result=revive.get('correction')
    self.Grammer_Result['text']=result
nlp=NLPcould()
