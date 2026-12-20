
from pathlib import Path

from django.views import View
from django.shortcuts import render
from django.http import Http404
from django.conf import settings

from openpyxl import load_workbook

class BaseExcelView(View):
    template_name = "excel/excel_reader.html"

    # Folder Excel
    excel_folder = Path(
        r"C:\Users\LENOVO\Desktop\Document JM\Importasaun_datoluk\IPL ORIGINAL"
    )

    def get_excel_files(self):
        """Hetan lista ficheiru Excel."""
        return sorted(
            self.excel_folder.glob("*.xlsx"),
            key=lambda file: file.name
        )

    def get_excel_file(self, filename):
        """Valida no hetan ficheiru Excel ne'ebe hili."""

        if not filename:
            return None

        file_path = (self.excel_folder / filename).resolve()

        if (
            file_path.parent != self.excel_folder.resolve()
            or file_path.suffix.lower() != ".xlsx"
            or not file_path.is_file()
        ):
            raise Http404("Excel file not found")

        return file_path

    def read_excel(self, file_path):
        """Lee workbook Excel."""

        workbook = load_workbook(
            file_path,
            read_only=True,
            data_only=True
        )

        sheet = workbook.active

        data = []

        for row in sheet.iter_rows(values_only=True):
            data.append(row)

        workbook.close()

        return {
            "sheet_name": sheet.title,
            "rows": data,
        }

    def get_context_data(self, **kwargs):
        """Prepara context ba template."""

        return {
            "excel_files": self.get_excel_files(),
            **kwargs,
        }

    def get(self, request, *args, **kwargs):

        filename = request.GET.get("file")
        excel_data = None

        if filename:
            file_path = self.get_excel_file(filename)
            excel_data = self.read_excel(file_path)

        context = self.get_context_data(
            filename=filename,
            excel_data=excel_data,
        )

        return render(
            request,
            self.template_name,
            context
        )