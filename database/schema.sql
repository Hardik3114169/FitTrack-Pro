

CREATE TABLE IF NOT EXISTS users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS trainers (
    trainer_id SERIAL PRIMARY KEY,
    trainer_name VARCHAR(100),
    specialization VARCHAR(100),
    experience INTEGER,
    contact_number VARCHAR(20),
    salary NUMERIC(10,2)
);

CREATE TABLE IF NOT EXISTS members (
    member_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER,
    gender VARCHAR(20),
    phone VARCHAR(20),
    email VARCHAR(100),
    address TEXT,
    height NUMERIC(5,2),
    weight NUMERIC(5,2),
    bmi NUMERIC(5,2),
    join_date DATE,
    membership_plan VARCHAR(50),
    expiry_date DATE,
    trainer_id INTEGER REFERENCES trainers(trainer_id),
    medical_notes TEXT,
    payment_status VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id SERIAL PRIMARY KEY,
    member_id INTEGER REFERENCES members(member_id),
    checkin_time TIMESTAMP,
    checkout_time TIMESTAMP,
    attendance_date DATE
);

CREATE TABLE IF NOT EXISTS payments (
    payment_id SERIAL PRIMARY KEY,
    member_id INTEGER REFERENCES members(member_id),
    amount NUMERIC(10,2),
    payment_date DATE,
    payment_method VARCHAR(50)
);

INSERT INTO users(username, password, role)
VALUES('admin', 'admin123', 'Admin');

ALTER TABLE members
ADD COLUMN photo_path TEXT;

select * from members;


ALTER TABLE members
ADD CONSTRAINT unique_member_phone UNIQUE(phone);

ALTER TABLE members
ADD CONSTRAINT unique_member_email UNIQUE(email);

ALTER TABLE trainers
ADD CONSTRAINT unique_trainer_contact UNIQUE(contact_number);


CREATE TABLE IF NOT EXISTS membership_plans (

    plan_id SERIAL PRIMARY KEY,

    plan_name VARCHAR(100) UNIQUE NOT NULL,

    duration_days INTEGER NOT NULL,

    price NUMERIC(10,2) NOT NULL,

    benefits TEXT
);



ALTER TABLE payments

ADD COLUMN IF NOT EXISTS total_fee NUMERIC(10,2),

ADD COLUMN IF NOT EXISTS pending_due NUMERIC(10,2),

ADD COLUMN IF NOT EXISTS gst_amount NUMERIC(10,2),

ADD COLUMN IF NOT EXISTS invoice_number VARCHAR(100);

select * from attendance;

select * from payments;

select * from membership_plans;


ALTER TABLE payments

ADD COLUMN IF NOT EXISTS is_renewal BOOLEAN DEFAULT FALSE


CREATE TABLE IF NOT EXISTS workout_plans (

    workout_id SERIAL PRIMARY KEY,

    workout_name VARCHAR(100),

    goal_type VARCHAR(100),

    duration VARCHAR(100),

    exercises TEXT
);


CREATE TABLE IF NOT EXISTS diet_plans (

    diet_id SERIAL PRIMARY KEY,

    diet_name VARCHAR(100),

    calories INTEGER,

    meal_plan TEXT,

    goal_type VARCHAR(100)
);

ALTER TABLE members

ADD COLUMN IF NOT EXISTS workout_id INTEGER,

ADD COLUMN IF NOT EXISTS diet_id INTEGER;


ALTER TABLE members

ADD COLUMN IF NOT EXISTS date_of_birth DATE;


select * from users;



INSERT INTO users
(
    username,
    password,
    role
)

VALUES

('reception', 'recep123', 'Receptionist'),

('trainer1', 'trainer123', 'Trainer');



select * from attendance;

trainer_id




CREATE TABLE IF NOT EXISTS settings (

    setting_id SERIAL PRIMARY KEY,

    gym_name VARCHAR(100),

    gym_logo TEXT,

    gst_number VARCHAR(50),

    gym_address TEXT,

    expiry_today_notification BOOLEAN DEFAULT TRUE,

    expiry_3days_notification BOOLEAN DEFAULT TRUE,

    expiry_7days_notification BOOLEAN DEFAULT TRUE,

    pending_payment_notification BOOLEAN DEFAULT TRUE,

    birthday_notification BOOLEAN DEFAULT TRUE,

    trainer_notification BOOLEAN DEFAULT TRUE
);

INSERT INTO settings
(
    gym_name
)

SELECT
    'FitTrack Pro'

WHERE NOT EXISTS (
    SELECT 1 FROM settings
);
SELECT member_id,
       name,
       photo_path
FROM members;