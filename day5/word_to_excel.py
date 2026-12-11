import argparse
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def clean_cell_text(cell) -> str:
    return "\n".join(
        paragraph.text.strip()
        for paragraph in cell.paragraphs
        if paragraph.text.strip()
    )


def convert_word_to_excel(input_path: str | Path, output_path: str | Path) -> int:
    input_file = Path(input_path)
    output_file = Path(output_path)

    if not input_file.is_file():
        raise FileNotFoundError(f"Nie znaleziono pliku: {input_file}")
    if input_file.suffix.lower() != ".docx":
        raise ValueError("Wejściowy plik musi mieć rozszerzenie .docx")
    if output_file.suffix.lower() != ".xlsx":
        raise ValueError("Wyjściowy plik musi mieć rozszerzenie .xlsx")

    document = Document(input_file)
    if not document.tables:
        raise ValueError("Dokument Word nie zawiera żadnych tabel")

    workbook = Workbook()
    workbook.remove(workbook.active)

    for table_number, table in enumerate(document.tables, start=1):
        worksheet = workbook.create_sheet(title=f"Tabela_{table_number}")

        for row_number, row in enumerate(table.rows, start=1):
            for column_number, cell in enumerate(row.cells, start=1):
                worksheet.cell(
                    row=row_number,
                    column=column_number,
                    value=clean_cell_text(cell),
                )

        for cell in worksheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="4472C4")

        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for column_cells in worksheet.columns:
            letter = get_column_letter(column_cells[0].column)
            max_length = max(
                (len(str(cell.value)) for cell in column_cells if cell.value is not None),
                default=10,
            )
            worksheet.column_dimensions[letter].width = min(max_length + 2, 50)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(output_file)
    return len(document.tables)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Konwertuje tabele z pliku Word .docx do osobnych arkuszy Excela."
    )
    parser.add_argument("input", help="Ścieżka do pliku wejściowego .docx")
    parser.add_argument("output", help="Ścieżka do pliku wynikowego .xlsx")
    return parser


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    try:
        table_count = convert_word_to_excel(args.input, args.output)
        print(f"Zapisano {table_count} tabel do pliku: {args.output}")
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))
