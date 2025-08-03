import tkinter as tk
from tkinter import filedialog, messagebox

def newFile():
    textArea.delete(1.0,tk.END)
    root.title("Untitled-NoteApp")
def openFile():
    filePath=filedialog.askopenfilename(defaultextension=".txt", filetypes= [("Text Documents", ".txt")])
    if filePath:
        textArea.delete(1.0, tk.END)
        with open(filePath, 'r') as file: 
            textArea.insert(tk.END, file.read())
        root.title(f"{filePath} - Note App")
        
def saveFile():
    filePath = filedialog.asksaveasfilename(defaultextension = '/txt', filetypes = [("Text Documents", ".txt")])
    if filePath:
        with open(filePath, 'w') as file: 
            file.write(textArea.get(1.0, tk.END))
        root.title(f"{filePath}-NoteApp")
        messagebox.showinfo("Save", "Saved successfully")


root=tk.Tk()
root.title("Note App")
root.geometry("600x400")


textArea=tk.Text(root, wrap='word', font=("Arial", 12))
textArea.pack(expand=True, fill='both')

menuBar=tk.Menu(root)

fileMenu=tk.Menu(menuBar, tearoff=0)
fileMenu.add_command(label='New', command=newFile)
fileMenu.add_command(label='Open', command=openFile)
fileMenu.add_command(label='Save', command=saveFile)
fileMenu.add_separator()
fileMenu.add_command(label='Exit', command=root.quit)

menuBar.add_cascade(label="File", menu=fileMenu)

root.config(menu=menuBar)

root.mainloop()