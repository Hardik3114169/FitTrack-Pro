class Trainer:
    """Data structure for trainer information."""

    def __init__(
        self,
        trainer_name,
        specialization,
        experience,
        contact_number,
        salary
    ):

        self.trainer_name = trainer_name
        self.specialization = specialization
        self.experience = experience
        self.contact_number = contact_number
        self.salary = salary