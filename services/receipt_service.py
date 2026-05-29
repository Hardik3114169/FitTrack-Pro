from UI import settings_ui
from UI import settings_ui
from services.settings_service import SettingsService
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter

from datetime import datetime


class ReceiptService:

    # ======================================================
    # GENERATE RECEIPT PDF
    # ======================================================

    @staticmethod
    def generate_receipt(payment_data):

        settings = SettingsService.get_settings()

        gym_name = settings[1]

        logo_path = settings[2]

        gst_number = settings[3]    

        gym_address = settings[4]

        invoice_number = payment_data[0]

        member_name = payment_data[1]

        amount = payment_data[2]

        gst = payment_data[3]

        pending_due = payment_data[4]

        payment_method = payment_data[5]

        payment_date = payment_data[6]

        filename = f"receipts/Receipt_{invoice_number}.pdf"

        pdf = SimpleDocTemplate(
            filename,
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        elements = []


        # ======================================================
        # LOGO
        # ======================================================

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

        # ======================================================
        # TITLE
        # ======================================================

        title = Paragraph(
            f"<b>{gym_name} Receipt</b>",
            styles['Title']
        )

        elements.append(title)

        elements.append(
            Spacer(1, 20)
        )

        # ======================================================
        # RECEIPT DETAILS
        # ======================================================

        details = [

            f"<b>Invoice Number:</b> {invoice_number}",

            f"<b>Member Name:</b> {member_name}",

            f"<b>Amount Paid:</b> ₹{amount}",

            f"<b>GST Number:</b> {gst_number}",

            f"<b>Pending Due:</b> ₹{pending_due}",

            f"<b>Payment Method:</b> {payment_method}",

            f"<b>Payment Date:</b> {payment_date}",

            f"<b>Generated On:</b> {datetime.now().strftime('%d-%m-%Y')}",

            
        ]

        for item in details:

            elements.append(
                Paragraph(
                    item,
                    styles['BodyText']
                )
            )

            elements.append(
                Spacer(1, 12)
            )

        # ======================================================
        # FOOTER
        # ======================================================

        footer = Paragraph(
            "<b>Thank You For Choosing FitTrack Pro</b>",
            styles['Heading2']
        )

        elements.append(footer)

        # ======================================================
        # BUILD PDF
        # ======================================================

        pdf.build(elements)

        return filename