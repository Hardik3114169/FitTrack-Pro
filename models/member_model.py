class Member:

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
        self.age = age if age and str(age).strip() != "None" else None
        self.gender = gender
        self.phone = phone
        self.email = email
        self.date_of_birth = date_of_birth
        self.address = address
        self.height = height if height and str(height).strip() != "None" else None
        self.weight = weight if weight and str(weight).strip() != "None" else None
        self.bmi = bmi if bmi and str(bmi).strip() != "None" else None
        self.join_date = join_date
        self.membership_plan = membership_plan
        self.expiry_date = expiry_date
        self.medical_notes = medical_notes
        self.trainer_id = trainer_id
        self.photo_path = photo_path