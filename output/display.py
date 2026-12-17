import os
import sys
import traceback

from pathlib import Path
from pypdf import PdfWriter
from pypdf.constants import PageLabelStyle


def wrap(f):
    def wrapped(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except BaseException as e:
            traceback.print_stack(file=sys.stderr)
            print(f"\033[91m{e}\033[0m", file=sys.stderr)
    return wrapped


@wrap
def process_part(filename: str):
    name_only = Path(filename).name
    print(f"Setting display of '{name_only}' to TwoPageRight")
    writer = PdfWriter()
    writer.append(filename)
    writer.set_page_layout("/TwoPageRight")
    writer.write(filename)


@wrap
def process_full_score(filename: str):
    name_only = Path(filename).name
    print(f"Processing full score '{name_only}'")
    writer = PdfWriter()
    writer.append(filename)
    if not writer.outline:
        print(f"    Adding outline items to '{name_only}'")
        writer.add_outline_item("Cover", 0)
        writer.add_outline_item("Score", 2)
    writer.set_page_layout("/TwoPageRight")
    writer.set_page_label(0, 0, prefix="Cover")
    writer.set_page_label(1, 1, prefix="Instrumentation")
    writer.set_page_label(2, 9, style=PageLabelStyle.DECIMAL)
    writer.write(filename)


def process_parts(dirname: str):
    full_score = "01 - Full score - Ach, dass ich Wassers gnug hätte.pdf"
    for filename in os.listdir(dirname):
        if not filename.endswith(".pdf"):
            continue
        full_filename = f"{dirname}/{filename}"
        if filename == full_score:
            process_full_score(full_filename)
        else:
            process_part(full_filename)


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.realpath(__file__))
    process_parts(script_dir)
