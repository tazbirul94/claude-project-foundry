-- Fictional documentation fixture; never auto-executed by Foundry.
CREATE TABLE clinic_appointment (
    id INTEGER PRIMARY KEY,
    patient_reference VARCHAR(80) NOT NULL,
    starts_at TIMESTAMP NOT NULL,
    cancelled_at TIMESTAMP NULL,
    external_reference VARCHAR(80) UNIQUE
);
