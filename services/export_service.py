import pandas as pd
import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)
from services.settings_service import SettingsService

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter


class ExportService:

    # ======================================================
    # EXPORT CSV
    # ======================================================

    @staticmethod
    def export_csv(data, columns, filename):

        df = pd.DataFrame(
            data,
            columns=columns
        )

        folder = "reports/csv"

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = f"{folder}/{filename}"

        df.to_csv(
            filepath,
            index=False
        )

    # ======================================================
    # EXPORT EXCEL
    # ======================================================

    @staticmethod
    def export_excel(data, columns, filename):

        df = pd.DataFrame(
            data,
            columns=columns
        )

        folder = "reports/excel"

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = f"{folder}/{filename}"

        df.to_excel(
            filepath,
            index=False
        )

    # ======================================================
    # EXPORT PDF
    # ======================================================

    @staticmethod
    def export_pdf(data, columns, filename):

        settings = SettingsService.get_settings()

        gym_name = settings[1]

        logo_path = settings[2]

        gst_number = settings[3]

        folder = "reports/pdf"

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = f"{folder}/{filename}"

        pdf = SimpleDocTemplate(
            filepath,
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        elements = []


        if logo_path:

            logo = Image(
                logo_path,
                width=80,
                height=80
            )

            elements.append(logo)

            elements.append(
                Spacer(1, 20)
            )

        title = Paragraph(
            f"<b>{gym_name} Report</b>",
            styles['Title']
        )

        gst = Paragraph(
            f"<b>GST:</b> {gst_number}",
            styles['BodyText']
        )

        elements.append(gst)

        elements.append(
            Spacer(1, 20)
        )

        elements.append(title)

        elements.append(
            Spacer(1, 20)
        )

        for row in data:

            text = " | ".join(
                [str(item) for item in row]
            )

            elements.append(
                Paragraph(
                    text,
                    styles['BodyText']
                )
            )

            elements.append(
                Spacer(1, 10)
            )

        pdf.build(elements)