import pdfplumber
import pandas as pd

# Path to your PDF
file_path = 'foo.pdf'

print("--- Flavor 1: Simple Text Extraction ---")
with pdfplumber.open(file_path) as pdf:
    # Extracts all text from the first page
    first_page = pdf.pages[0]
    text = first_page.extract_text()
    print(text if text else "No text found.")

print("\n--- Flavor 2: Structured Table Extraction ---")
with pdfplumber.open(file_path) as pdf:
    # Locates the table grid and extracts data
    table = pdf.pages[0].extract_table()

    if table:
        # Convert the list of lists into a clean DataFrame
        df = pd.DataFrame(table[1:], columns=table[0])
        print(df)
        # Record it to a CSV
        df.to_csv('extracted_data.csv', index=False)
    else:
        print("No table detected on this page.")