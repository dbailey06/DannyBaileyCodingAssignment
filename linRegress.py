import pandas as pd
import sys
import tkinter as tk
from tkinter import ttk
from pathlib import Path
import linRegressVisual

class SearchableCombobox(ttk.Combobox):
    def __init__(self, master=None, **kw):
        super().__init__(master, **kw)
        self.options = list(self["values"])  # Store original options
        self.bind("<KeyRelease>", self._filter_options)

    def _filter_options(self, event):
        typed_value = self.get().lower()
        if not typed_value:
            # If entry is empty, show all options
            self["values"] = self.options
        else:
            # Filter options based on typed value (case-insensitive, contains)
            filtered_options = [
                option for option in self.options 
                if option.lower().find(typed_value) > -1
            ]
            self["values"] = filtered_options
#select store for linear regression visual.
def main():
    def get_selected_option():
        selected_value = dropdown_var.get()   
        selectedDf = salesDf[(salesDf['supermarket'].astype(str) == selected_value)]
        linRegressVisual.displayPlot(selectedDf, salesDf['supermarket'])

    item_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/item.csv"
    sales_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/sales.csv"
    promotion_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/promotion.csv"

    salesDf = pd.read_csv(sales_path)

    root = tk.Tk()
    root.title("Select store")
    
    codeVal = 'x'

    dropdown_var = tk.StringVar(root)

    storeList = salesDf['supermarket'].unique().tolist()

    labelStore = tk.Label(root, text="Store")
    labelStore.pack(pady=5)
    
    search_combo = SearchableCombobox(root, textvariable=dropdown_var, values=storeList, width=50)
    search_combo.pack(padx=20, pady=20, fill=tk.X)

    button = tk.Button(root, text="Get Store", command=get_selected_option)
    button.pack(pady=5)

    result_label = tk.Label(root, text="")
    result_label.pack(pady=5)

    root.mainloop()
    
if __name__ == "__main__":
    main()