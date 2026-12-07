# 3ds Max Scene Validation Tool

A Python-based tool for automating quality checks of Autodesk 3ds Max scene files.

The tool processes a list of `.max` files defined in an Excel workbook, analyzes each scene against a set of predefined validation rules, and writes the results back to the workbook.

It is designed to simplify scene validation and help identify potential issues in 3D production pipelines.

## Features

The tool performs the following checks for each scene:

- **Animation Layers** – Detects whether the scene contains animation layers.
- **Layer 0 Objects** – Counts the number of objects assigned to Layer 0.
- **Root Objects** – Counts objects that have no parent.
- **V-Ray Materials** – Validates scene materials against a predefined list of approved V-Ray material types.

Additional functionality:

- Processes multiple scene files from a single Excel workbook.
- Skips rows already marked as processed.
- Writes validation results directly to the Excel workbook.
- Reports missing scene files.
- Automatically opens the updated workbook when processing is complete.

**The tool does not save or modify the original 3ds Max scene files.**

## Requirements

- Autodesk 3ds Max
- V-Ray for 3ds Max
- Python environment provided by 3ds Max
- `openpyxl`

### Dependencies

The tool requires the `openpyxl` Python package.

The package may already be available in your 3ds Max
Python environment.

If not, install it using the Python interpreter
bundled with 3ds Max:

```bash
python.exe -m pip install openpyxl

## Usage

1. Open the Excel template located in the `data` folder.
2. Add the paths to the 3ds Max scene files you want to validate in column B (`Max-file`).
3. Save the workbook.
4. Launch `main.py` from the 3ds Max Python environment.
5. Select the Excel workbook when prompted.
6. The tool processes the listed scene files and writes the validation results to the workbook.

The updated workbook is automatically opened when processing is complete.

### Excel Workbook Structure

The workbook uses the following columns:

| Column | Description |
|---|---|
| A – Excl | Processing flag. Rows with a value in this column are skipped. |
| B – Max-file | Path to the 3ds Max scene file. |
| C – Animation Layers | Indicates whether animation layers are present. |
| D – Layer 0 Objects | Number of objects assigned to Layer 0. |
| E – Root Objects | Number of objects without a parent. |
| F – V-Ray Materials | Indicates whether all scene materials are approved. |

The tool uses the active worksheet and expects the headers in the first row.

## Project Structure

```text
MaxFileComplianceChecker/
│
├── data/
│   └── template.xlsx
│
├── src/
│   ├── main.py
│   ├── excel_tools.py
│   └── scene_checks.py
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

### Code Organization

- **main.py** – Entry point and user interaction.
- **excel_tools.py** – Handles Excel workbook processing and result reporting.
- **scene_checks.py** – Contains the scene analysis and validation logic.
- **template.xlsx** – Example Excel workbook used to define the scenes to validate.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.