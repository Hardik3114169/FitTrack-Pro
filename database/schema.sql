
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
    date DATE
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


CREATE TABLE IF NOT EXISTS attendance (

    attendance_id SERIAL PRIMARY KEY,

    member_id INTEGER REFERENCES members(member_id),

    checkin_time TIMESTAMP,

    checkout_time TIMESTAMP,

    attendance_date DATE
);
