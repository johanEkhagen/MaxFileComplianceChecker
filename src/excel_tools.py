from pymxs import runtime as rt
from openpyxl import load_workbook
from pathlib import Path

from scene_checks import SceneAnalyzer

# =====================================================
# EXCEL
# =====================================================

class WorkbookProcessor:
    def __init__(self, filepath):
        self.filepath = Path(filepath)

        self.workbook = load_workbook(filepath)
        self.sheet = self.workbook.active

    def process(self):
        empty_rows = 0
        row = 2

        while empty_rows < 25:
            scene_file = self.sheet.cell(row=row, column=2).value

            if scene_file:
                empty_rows = 0
            else:
                empty_rows += 1

            processed = self.sheet.cell(row=row, column=1).value

            if not processed and scene_file:
                self.process_row(row, scene_file)

            row += 1

        self.workbook.save(self.filepath)

    def process_row(self, row, scene_file):
        print(f"Row {row}")

        scene_file = Path(scene_file)

        if not scene_file.exists():
            print(f"Missing file: {scene_file}")
            return

        report = SceneAnalyzer.analyze(str(scene_file))

        column = 3

        self.sheet.cell(
            row,
            column,
            "Yes" if report.has_anim_layers else "No"
        )
        column += 1

        self.sheet.cell(
            row,
            column,
            report.layer_zero_objects
        )
        column += 1

        self.sheet.cell(
            row,
            column,
            report.root_objects
        )
        column += 1

        self.sheet.cell(
            row,
            column,
            "Yes" if report.materials_ok else "No"
        )