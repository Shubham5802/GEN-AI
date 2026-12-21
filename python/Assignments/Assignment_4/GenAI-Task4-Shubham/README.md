# Assignment 4: File Handling (Read, Write, Append, Modes)

**Name:** Shubham
**Project:** Sales data utilities for a small retail analytics team

## Files

| File | Description |
|------|-------------|
| `file_handling.ipynb` | Jupyter notebook with the solution. Each task is in its own labelled code cell. |
| `sales_data.txt` | Sales amounts, one per line, including the appended sales. |
| `products.txt` | Product names and prices from Task 5. |
| `discount_report.txt` | Discounted price report from Task 7. |
| `README.md` | This file. |

## How to run

1. Open `file_handling.ipynb` in VS Code or Jupyter.
2. Select a Python 3 kernel.
3. Run the task cells one at a time. Tasks 5, 6 and 7 ask for keyboard input.

Tasks 2, 3 and 4 expect `sales_data.txt` to hold one number per line. The last step of Task 1 rewrites the file in comma-separated format, so restore the one-per-line data before running Task 2.

Only standard Python file handling is used, plus `os.path.exists()` in Task 6.

## What each task does

### Task 1: Write Sales Records
- Writes each sale to `sales_data.txt` on a new line, then reads and prints the file.
- Extra: rewrites the data in comma-separated format and prints it.

### Task 2: Read the File in Different Ways
- Prints the whole file with `read()`.
- Prints the first line with `readline()`.
- Uses `readlines()` to build a list of integers.

### Task 3: Append New Sales
- Appends 5000, 2500 and 1700 in append mode, then prints the updated file.
- Extra: prints the total number of lines.

### Task 4: Summary Report
- Reads the sales values and prints the total, highest, lowest and average sale.

### Task 5: Product Info File
- Asks for 3 product names and prices and writes them to `products.txt`.
- Reads the file and prints each line.

### Task 6: Read a File Safely
- Asks for a filename and prints the file if it exists.
- Otherwise prints "File not found. Please check the filename".

### Task 7: Export Discounted Prices
- Asks for a discount percentage and writes each product, original price and discounted price to `discount_report.txt`.
- Reads the report and prints it.
- Extra: prints the total number of items and an average figure in the terminal.
