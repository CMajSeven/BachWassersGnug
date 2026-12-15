import os

from pathlib import Path
from pypdf import PdfWriter

def set_page_display(filename: str):
    if not filename.endswith(".pdf"):
        return
    writer = PdfWriter()
    writer.append(filename)
    name_only = Path(filename).name
    print(f"Setting display of '{name_only}' to TwoPageRight")
    writer.write(filename)

def process_dir(dirname: str):
    for filename in os.listdir(dirname):
        filename = f"{dirname}/{filename}"
        set_page_display(filename)
    

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.realpath(__file__))
    parts_dir = "."
    process_dir(parts_dir)
