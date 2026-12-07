import os
import sys
from pathlib import Path

project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pymxs import runtime as rt

from excel_tools import WorkbookProcessor


# =====================================================
# UI
# =====================================================

def select_excel_file():
    return rt.getOpenFileName(
        caption="Choose Excel file...", types="Excel file (*.xlsx)|*.xlsx|All files (*.*)|*.*", filename=r""
    )


# =====================================================
# MAIN
# =====================================================

def main():
    excel_file = select_excel_file()

    if not excel_file:
        print("No file selected.")
        return

    WorkbookProcessor(excel_file).process()

    print("Done!")
    os.startfile(excel_file)






if __name__ == "__main__":
    main()