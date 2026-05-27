class Attendance:
    """Represents a member attendance record for one day."""

    def __init__(

        self,

        member_id,

        checkin_time,

        checkout_time,

        attendance_date
    ):

        self.member_id = member_id

        self.checkin_time = checkin_time

        self.checkout_time = checkout_time

        self.attendance_date = attendance_date