class Payment:
    """Represents a payment entry for a member."""

    def __init__(

        self,

        member_id,

        amount,

        payment_date,

        payment_method,

        total_fee,

        pending_due,

        gst_amount,

        invoice_number,

        is_renewal
    ):

        self.member_id = member_id

        self.amount = amount

        self.payment_date = payment_date

        self.payment_method = payment_method

        self.total_fee = total_fee

        self.pending_due = pending_due

        self.gst_amount = gst_amount

        self.invoice_number = invoice_number

        self.is_renewal = is_renewal