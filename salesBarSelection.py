import pandas as pd
import sys
import tkinter as tk
from tkinter import ttk
from pathlib import Path
import salesVisual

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

def main():
    def get_selected_option():
        selected_value = dropdown_var.get()
        filtered_df = itemDf[itemDf['desc'] == selected_value]['code'].unique()   
        selectedDf = salesDf[(salesDf['code'] == filtered_df[0])]
        selectedDf = selectedDf[(salesDf['week'].astype(str) == dropdown.get())]
        salesVisual.displayPlot(selectedDf[['supermarket', 'units']], dropdown.get(), dropdown_var.get())
        
    def get_second_dropdown_options(event):
        selected_value = dropdown_var.get()
        filtered_df = itemDf[itemDf['desc'] == selected_value]['code'].unique()
        result_label.config(text=f"Selected: {filtered_df}")
        weekList = salesDf[salesDf['code'] == filtered_df[0]]['week'].unique().tolist()
        dropdown.config(values=weekList)
        dropdown.set('') # Clear previous selection

    item_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/item.csv"
    sales_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/sales.csv"
    promotion_path = str(Path(__file__).absolute().parent) + "/Data Sciene Internship Assignment Datasets/promotion.csv"

    itemDf = pd.read_csv(item_path)
    salesDf = pd.read_csv(sales_path)

    root = tk.Tk()
    root.title("Select item")

    dropdown_var = tk.StringVar(root)

    itemDf['desc'] = itemDf['code'].astype(str).str.cat(itemDf['descrption'], sep='-')

    itemList = itemDf['desc'].unique().tolist()

    labelItem = tk.Label(root, text="Item")
    labelItem.pack(pady=5)
    
    search_combo = SearchableCombobox(root, textvariable=dropdown_var, values=itemList, width=50)
    search_combo.pack(padx=20, pady=20, fill=tk.X)
    search_combo.bind('<<ComboboxSelected>>', get_second_dropdown_options)

    labelWeek = tk.Label(root, text="Week")
    labelWeek.pack(pady=5)

    dropdown = ttk.Combobox(root, width=50)
    dropdown.pack(pady=10)

    button = tk.Button(root, text="Get Item", command=get_selected_option)
    button.pack(pady=5)

    result_label = tk.Label(root, text="")
    result_label.pack(pady=5)

    root.mainloop()
    
if __name__ == "__main__":
    main()