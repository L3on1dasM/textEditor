import sys #This module gives me access to different libraries and functions
v = sys.version #It imports a different library depending on what version of python there is. The command itself grabs my current python version and stores it in a variable named v
if "2.7" in v:
    from Tkinter import * #Tkinter is a small library for graphical interface
    import tkFileDialog #This allows the programm to interract with files of the computer
elif "3.3" in v or "3.4" in v:
    from tkinter import *
    from tkinter import filedialog as tkFileDialog

root = Tk()                  
root.title("Text Editor")    # It's Different from the tutorial because the tutorial was made for people who use Mac or WIndows
text = Text(root) #Creates a typing area
text.grid() #Telling pyhton how to arrange the widget
def saveas():  #This function grabs text,asks where to put it and writes it to the computer
    global text  #This grabs the text from the box variable above
    t = text.get("1.0", "end-1c") #text.get>Extracts the exact characters, "1.0.">Line 1, character 0>THe absolute begining of a document end-1c>End -1 character.Tkinter adds a blank line at the end of every box, the -1c chops that off so i don't have an extra blank space
    savelocation = tkFileDialog.asksaveasfilename() #This makes the native os to ask how should this file be named and where should it be saved
    file1=open(savelocation, "w+") #open(...w) creates a brand new physical file on the hardware at the chosen location. w+> Stands for write and create-tells linux to create a new file or overwrite the file if it already exists
    file1.write(t) #dumps text (t) directly into the file
    file1.close() #closes the connection to my hard drive saving the file safely. If I forget to close it the file can be corrupted
button = Button(root, text="Save", command=saveas) #Creates a clickable button inside my main window. text="Save">The label printed on top of the button. command=saveas>tellstkinter to jump into saveas() when the user clicks the button, passing the function itself as a command and not running it immediately
button.grid() #places the button right below the text area on the screen
def FontHelvetica(): #Function for changing the text style in the editor

    global text
    text.config(font="Helvetica")
def FontCourier():
    global text
    text.config(font="Courier")
font=Menubutton(root, text="Font") #Looks like a regular button but when a user clicks it it doesnt run a function immediately but it reveals a list of hidden options
font.grid() #font is placed as an option in the manu button
font.menu=Menu(font, tearoff=0) #creates a physical drop down link that holds my options
font["menu"]=font.menu #Even though I created the drop down list and told it that it belongs in the font menu, Tkinter still needs a specific instruction toactually display the specific list when a button is clicked.
helvetica=IntVar() 
courier=IntVar() #IntVar is a special data holder specifically build for TKinter, 0=The font is turned off, 1=THe font is turned on.
font.menu.add_checkbutton(label="Courier", variable=courier, command=FontCourier) #add_checkbutton>Instead of adding a standard flat button this tells Tkinter to put a checkbox item inside the drpdown list, label="Courier"> The text that appears in the menu
font.menu.add_checkbutton(label="Helvetica", variable=helvetica, command=FontHelvetica)

# ----MY NOTES SO I CAN ACTUALLY LEARN----
#root> You were telling Python: "Go to the operating system, request a blank window frame, and name it root so I can talk to it in my code."
#why is it called root? t gets its name from computer science "tree" structures. The root of a tree is the very bottom base from which all branches grow. In your app:
#The Root: Your main window.The Branches: Your widgets (Text, Button, Menu).
#You could technically name it anything you want—like window = Tk() or main_frame = Tk()—but almost every Python programmer uses the name root because it instantly tells anyone reading your code: "This is the main window of the app."
#so button, font and text are all from tkinter/Tkinter?>Yes. Text>Want a place to type? Pull out a Text brick. Button>Want something to click? Pull out a Button brick.
#Menubutton/menu>Want a dropdown? Pull out a Menubutton and a Menu brick.

root.mainloop() #This keeps the window open


