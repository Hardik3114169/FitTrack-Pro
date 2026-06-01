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
import os

from utils.resource_path import get_writable_path, resource_path


class ReceiptService:

    
    # GENERATE RECEIPT PDF
    
    @staticmethod
    def generate_receipt(payment_data):

        settings = SettingsService.get_settings()

        gym_name = settings[1]

        logo_path = settings[2]

        gst_number = settings[3]    

        gym_address = settings[4]

        # Treeview columns: [0]=Payment ID, [1]=Member Name, [2]=Amount,
        # [3]=GST, [4]=Pending Due, [5]=Method, [6]=Invoice, [7]=Date, [8]=Renewal
        invoice_number = payment_data[6]

        member_name = payment_data[1]

        amount = payment_data[2]

        gst = payment_data[3]

        pending_due = payment_data[4]

        payment_method = payment_data[5]

        payment_date = payment_data[7]

        receipts_dir = get_writable_path("receipts")
        os.makedirs(receipts_dir, exist_ok=True)

        filename = os.path.join(receipts_dir, f"Receipt_{invoice_number}.pdf")

        pdf = SimpleDocTemplate(
            filename,
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        elements = []


        
        # LOGO
        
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
                    print("Error loading logo in receipt:", e)

        
        # TITLE
        
        title = Paragraph(
            f"<b>{gym_name} Receipt</b>",
            styles['Title']
        )

        elements.append(title)

        elements.append(
            Spacer(1, 20)
        )

        
        # RECEIPT DETAILS
        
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

        
        # FOOTER
        
        footer = Paragraph(
            "<b>Thank You For Choosing FitTrack Pro</b>",
            styles['Heading2']
        )

        elements.append(footer)

        
        # BUILD PDF
        
        pdf.build(elements)

        # Auto-open the generated receipt
        try:
            os.startfile(filename)
        except Exception as e:
            print("Could not auto-open receipt:", e)

        return filename