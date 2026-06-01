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

from utils.resource_path import get_writable_path, resource_path


class ExportService:

    
    # EXPORT CSV
    @staticmethod
    def export_csv(data, columns, filename):

        df = pd.DataFrame(
            data,
            columns=columns
        )

        folder = get_writable_path("reports/csv")

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = os.path.join(folder, filename)

        df.to_csv(
            filepath,
            index=False
        )

        # Auto-open after export
        try:
            os.startfile(filepath)
        except Exception as e:
            print("Could not auto-open CSV:", e)

        return filepath

    
    # EXPORT EXCEL
    
    @staticmethod
    def export_excel(data, columns, filename):

        df = pd.DataFrame(
            data,
            columns=columns
        )

        folder = get_writable_path("reports/excel")

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = os.path.join(folder, filename)

        df.to_excel(
            filepath,
            index=False
        )

        # Auto-open after export
        try:
            os.startfile(filepath)
        except Exception as e:
            print("Could not auto-open Excel:", e)

        return filepath

    
    # EXPORT PDF

    @staticmethod
    def export_pdf(data, columns, filename):

        settings = SettingsService.get_settings()

        gym_name = settings[1] 

        logo_path = settings[2]

        gst_number = settings[3]

        folder = get_writable_path("reports/pdf")

        os.makedirs(
            folder,
            exist_ok=True
        )

        filepath = os.path.join(folder, filename)

        pdf = SimpleDocTemplate(
            filepath,
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        elements = []

        if logo_path:
            resolved_path = resource_path(logo_path)
            if not os.path.exists(resolved_path):
                resolved_path = logo_path
                
            if os.path.exists(resolved_path):
                try:
                    logo = Image(
                        resolved_path,
                        width=80,
                        height=80
                    )
                    elements.append(logo)
                    elements.append(
                        Spacer(1, 20)
                    )
                except Exception as e:
                    print("Error loading logo in PDF:", e)

        title = Paragraph(
            f"<b>{gym_name} Report</b>",
            styles['Title']
        )

        gst = Paragraph(
            f"<b>GST:</b> {gst_number}",
            styles['BodyText']
        )

        elements.append(title)

        elements.append(
            Spacer(1, 20)
        )

        elements.append(gst)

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

        # Auto-open after export
        try:
            os.startfile(filepath)
        except Exception as e:
            print("Could not auto-open PDF:", e)

        return filepath