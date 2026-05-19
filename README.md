# PDF Serial Number Extractor (RPA Module)

## 📖 About the Project
This repository contains a Python-based Robotic Process Automation (RPA) module designed to extract hardware serial numbers from unstructured PDF invoices. 

Business documents rarely follow a strict standard. By leveraging the `pdfplumber` library and Regular Expressions (Regex), this script acts as a robust data-extraction engine that identifies potential hardware serial numbers based on string patterns rather than relying on static labels (like "S/N:"). 

It is built as a foundational module, ready to be integrated into broader IT asset management and documentation workflows.

## ✨ Key Features
* **Unstructured Data Parsing:** Accurately extracts raw text from complex, unstandardized PDF invoices.
* **Heuristic Regex Matching:** Uses a broad Regex pattern (`\b[A-Z0-9]{6,20}\b`) to capture all potential serial numbers, ignoring irrelevant document noise.
* **Deduplication:** Automatically filters out duplicate entries from the scanned document.

## ⚙️ Prerequisites
* Python 3.14 or higher
* `pdfplumber`


💻 Usage
Place your target PDF invoice in the same directory as the script.

Update the target file name in the script execution block.

Run the application from your terminal:
python czytnik_pdf.py


📄 License
Distributed under the MIT License.