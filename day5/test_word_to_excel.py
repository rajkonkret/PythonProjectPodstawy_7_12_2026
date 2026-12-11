import tempfile
import unittest
from pathlib import Path

from docx import Document
from openpyxl import load_workbook

from word_to_excel import convert_word_to_excel


class WordToExcelTests(unittest.TestCase):
    def test_converts_two_tables_to_separate_sheets(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            temp_path = Path(temp_directory)
            word_path = temp_path / "sample.docx"
            excel_path = temp_path / "result.xlsx"

            document = Document()
            first_table = document.add_table(rows=2, cols=2)
            first_table.cell(0, 0).text = "Imię"
            first_table.cell(0, 1).text = "Wiek"
            first_table.cell(1, 0).text = "Anna"
            first_table.cell(1, 1).text = "25"

            second_table = document.add_table(rows=2, cols=2)
            second_table.cell(0, 0).text = "Miasto"
            second_table.cell(0, 1).text = "Kod"
            second_table.cell(1, 0).text = "Warszawa"
            second_table.cell(1, 1).text = "00-001"
            document.save(word_path)

            table_count = convert_word_to_excel(word_path, excel_path)

            workbook = load_workbook(excel_path)
            self.assertEqual(table_count, 2)
            self.assertEqual(workbook.sheetnames, ["Tabela_1", "Tabela_2"])
            self.assertEqual(workbook["Tabela_1"]["A1"].value, "Imię")
            self.assertEqual(workbook["Tabela_1"]["B2"].value, "25")
            self.assertEqual(workbook["Tabela_2"]["A2"].value, "Warszawa")

    def test_document_without_tables_returns_error(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            temp_path = Path(temp_directory)
            word_path = temp_path / "empty.docx"
            excel_path = temp_path / "result.xlsx"

            document = Document()
            document.add_paragraph("Bez tabel")
            document.save(word_path)

            with self.assertRaisesRegex(ValueError, "nie zawiera żadnych tabel"):
                convert_word_to_excel(word_path, excel_path)


if __name__ == "__main__":
    unittest.main()
