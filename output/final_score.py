from pypdf import PdfWriter
from pypdf.constants import PageLabelStyle

score_file = "01 - Full score - Ach, dass ich Wassers gnug hätte.pdf"

def main():
    writer = PdfWriter()
    writer.append(score_file)
    writer.add_outline_item("Cover", 0)
    writer.add_outline_item("Score", 2)
    writer.set_page_layout("/TwoPageRight")
    writer.set_page_label(0, 0, prefix="Cover")
    writer.set_page_label(1, 1, prefix="Instrumentation")
    writer.set_page_label(2, 9, style=PageLabelStyle.DECIMAL)
    writer.write(score_file)

if __name__ == "__main__":
    main()