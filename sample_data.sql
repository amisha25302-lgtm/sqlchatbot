USE edistrict;

INSERT INTO citizens (full_name, date_of_birth, address, phone, district) VALUES
('Anjali Sharma', '1988-04-12', '12 Rose Avenue', '9876543210', 'Central'),
('Rakesh Kumar', '1975-10-21', '45 Lake Road', '9123456780', 'North'),
('Priya Singh', '1993-01-05', '99 Garden Street', '9988776655', 'East');

INSERT INTO certificate_applications (citizen_id, certificate_type, status, applied_at, approved_at) VALUES
(1, 'Income', 'Approved', '2026-05-01 09:30:00', '2026-05-03 14:00:00'),
(2, 'Residence', 'Pending', '2026-05-05 11:20:00', NULL),
(3, 'Income', 'Rejected', '2026-05-02 15:45:00', NULL),
(1, 'Income', 'Approved', '2026-05-10 10:00:00', '2026-05-12 09:00:00');

INSERT INTO issued_certificates (application_id, issue_date, expiration_date, details) VALUES
(1, '2026-05-04', '2027-05-04', 'Income certificate for Anjali Sharma'),
(4, '2026-05-13', '2027-05-13', 'Income certificate for Anjali Sharma');
