import subprocess
import tkinter as tk
from tkinter import ttk

def main():
    def get_selected_option():
        selected_value = dropdown_var.get()
        OpenWindowForAnalysis(dropdown.get())
    #Runs the UI to gather selections for the visualization 
    def OpenWindowForAnalysis(AnalysisWindow):
        match AnalysisWindow:
            case "Supermarket total units sold of item":
                subprocess.run(["python", "salesBarSelection.py"])
            case "Supermarket Linear regression by week":
                subprocess.run(["python", "linRegress.py"])
    

    root = tk.Tk()
    root.title("Select visual")

    dropdown_var = tk.StringVar(root)

    itemList = list(("Supermarket total units sold of item", "Supermarket Linear regression by week"))

    labelItem = tk.Label(root, text="Pick Visual")
    labelItem.pack(pady=5)

    dropdown = ttk.Combobox(root, width=50, values=itemList)
    dropdown.pack(pady=10)

    button = tk.Button(root, text="Get Visual", command=get_selected_option)
    button.pack(pady=5)

    result_label = tk.Label(root, text="")
    result_label.pack(pady=5)

    root.mainloop()
    
if __name__ == "__main__":
    main()