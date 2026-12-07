# 3ds Max Scene Validation Tool

A Python tool for Autodesk 3ds Max that analyzes scene files listed in an Excel workbook and writes validation results back to the workbook.

## Features

The scene files to check can you list in the Excel-file. Use the template found in data folder.
The tool does not make any changes to the Max files!
The tool performs the following checks for each scene:

- Detects animation layers
- Counts objects on Layer 0
- Counts root-level objects
- Validates materials against an approved V-Ray material list
- Writes results directly to the Excel workbook
- Automatically opens the updated workbook when processing is complete

## Requirements

- Autodesk 3ds Max
- V-Ray
- Python for 3ds Max
- openpyxl

Install openpyxl:

```bash
pip install openpyxl