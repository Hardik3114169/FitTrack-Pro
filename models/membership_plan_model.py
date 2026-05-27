class MembershipPlan:
    """Represents a membership package offered by the gym."""

    def __init__(

        self,

        plan_name,

        duration_days,

        price,

        benefits
    ):

        self.plan_name = plan_name

        self.duration_days = duration_days

        self.price = price

        self.benefits = benefits