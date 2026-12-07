import os
from pathlib import Path

from openpyxl import load_workbook
from pymxs import runtime as rt

from excel_tools import WorkbookProcessor


# =====================================================
# UI
# =====================================================

def select_excel_file():
    return rt.getOpenFileName(
        caption="Välj definitionsfil...", types="Excel-fil (*.xlsx)|*.xlsx|Alla filer (*.*)|*.*", filename=r"C:\Comps\comps_to_check.xlsx"
    )


# =====================================================
# MAIN
# =====================================================

def main():
    excel_file = select_excel_file()

    if not excel_file:
        print("Ingen fil valdes")
        return

    WorkbookProcessor(excel_file).process()

    print("Done!")
    os.startfile(excel_file)






if __name__ == "__main__":
    main()