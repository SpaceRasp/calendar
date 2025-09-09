from tkinter import *
import calendar
#creating window
window = Tk()
#giving window title
window.title("Calendar App")

#function to how calendar
def showcal():
    #creating new window
    root = Tk()
    root.title("Calendar")
    root.geometry("1920x1080")
    #get the year which the user has typed in

    year = int(year_input.get())
    cal_content = calendar.calendar(year)
    cal_year = Label(root,text =cal_content,font="Calibri 10 bold")
    cal_year.grid(row=3, column=1, padx=20)
    root.mainloop()

#Fix the size of window
window.geometry("600x700")
#giving background color for window
window.config(background="teal")
#creating_text
calendar_title = Label(window,text="Calendar",bg="teal", fg="White", font=("Calibri", 30 , "bold"))
calendar_title.pack()

Enter_Year = Label(window,text="Enter Year",bg="teal", fg="purple", font=("Calibri", 20))
Enter_Year.pack()

year_input = Entry(window,width=30)
year_input.pack()
#Creating buttons
show_button = Button(window, text="SHOW", bg="Teal", fg="Purple" ,command=showcal)
show_button.pack()

exit_button = Button(window, text="EXIT", bg="red", fg="teal")
exit_button.pack()

window.mainloop()


