class Member:
    """Simple data holder for member records."""

    def __init__(
        self,
        name,
        age,
        gender,
        phone,
        email,
        date_of_birth,
        address,
        height,
        weight,
        bmi,
        join_date,
        membership_plan,
        expiry_date,
        trainer_id,
        medical_notes,  
        photo_path
    ):

        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.email = email
        self.date_of_birth = date_of_birth
        self.address = address
        self.height = height
        self.weight = weight
        self.bmi = bmi  
        self.join_date = join_date
        self.membership_plan = membership_plan
        self.expiry_date = expiry_date
        self.medical_notes = medical_notes
        self.trainer_id = trainer_id
        self.photo_path = photo_path