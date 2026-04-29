# import sys
#
# print("--- Connection Verified ---")
# print(f"Interpreter Path: {sys.executable}")
# print(f"Python Version:   {sys.version}")
import camelot

tables = camelot.read_pdf('foo.pdf', pages='1')
# print(tables)
tables.export('foo.csv', f='csv', compress=True)
tables[0].to_csv('foo.csv')