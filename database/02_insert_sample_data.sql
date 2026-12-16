
USE SmartEVChargingDB;
GO

-- 1. STATIONS
INSERT INTO Station (StationName, City, Address, Status) VALUES
('GreenCharge Central', 'Chennai', 'Anna Salai', 'Active'),
('EV Power Hub', 'Bengaluru', 'MG Road', 'Active'),
('RapidCharge Point', 'Hyderabad', 'Hitech City', 'Active'),
('EcoVolt Station', 'Coimbatore', 'Avinashi Road', 'Active'),
('Smart Energy Hub', 'Mumbai', 'Andheri East', 'Active');

-- 2. CONNECTOR TYPES
INSERT INTO ConnectorType (ConnectorName) VALUES
('CCS2'),
('CHAdeMO'),
('Type 2'),
('GB/T'),
('AC Type 1');

-- 3. CHARGERS
INSERT INTO Charger
(StationID, ConnectorTypeID, PowerRating, Status, TariffPerKWh)
VALUES
(1, 1, 60, 'Available', 18.00),
(1, 3, 22, 'Available', 12.00),
(2, 1, 120, 'Available', 20.00),
(2, 2, 50, 'Available', 17.00),
(3, 1, 100, 'Available', 19.00),
(3, 4, 40, 'Available', 15.00),
(4, 3, 22, 'Available', 11.00),
(4, 5, 30, 'Available', 13.00),
(5, 1, 150, 'Available', 22.00),
(5, 2, 50, 'Available', 18.00);

-- 4. DRIVERS
INSERT INTO Driver
(DriverName, Email, Phone, WalletBalance)
VALUES
('Arun Kumar', 'arun@example.com', '9876543210', 5000),
('Priya Sharma', 'priya@example.com', '9876543211', 6000),
('Rahul Verma', 'rahul@example.com', '9876543212', 4500),
('Sneha Reddy', 'sneha@example.com', '9876543213', 7000),
('Karthik Raj', 'karthik@example.com', '9876543214', 5500);

-- 5. VEHICLES
INSERT INTO Vehicle
(DriverID, RegistrationNumber, VehicleModel)
VALUES
(1, 'TN01EV1001', 'Tata Nexon EV'),
(2, 'KA03EV2002', 'MG ZS EV'),
(3, 'TS09EV3003', 'Hyundai Kona'),
(4, 'TN38EV4004', 'BYD Atto 3'),
(5, 'MH02EV5005', 'Tata Tiago EV');

-- 6. VEHICLE CONNECTOR COMPATIBILITY
INSERT INTO VehicleConnectorType (VehicleID, ConnectorTypeID) VALUES
(1, 1), (1, 3),
(2, 1), (2, 2),
(3, 1), (3, 5),
(4, 1), (4, 3),
(5, 3), (5, 5);

-- 7. RESERVATIONS
INSERT INTO Reservation
(DriverID, VehicleID, ChargerID, StartTime, EndTime, Status)
VALUES
(1, 1, 1, '2026-11-01 09:00', '2026-11-01 10:00', 'Completed'),
(2, 2, 3, '2026-11-02 10:00', '2026-11-02 11:00', 'Completed'),
(3, 3, 5, '2026-11-03 11:00', '2026-11-03 12:00', 'Completed'),
(4, 4, 2, '2026-11-04 09:00', '2026-11-04 10:00', 'Completed'),
(5, 5, 7, '2026-11-05 10:00', '2026-11-05 11:00', 'Completed'),
(1, 1, 3, '2026-11-06 12:00', '2026-11-06 13:00', 'Completed'),
(2, 2, 4, '2026-11-07 09:00', '2026-11-07 10:00', 'Completed'),
(3, 3, 9, '2026-11-08 10:00', '2026-11-08 11:00', 'Completed'),
(4, 4, 5, '2026-11-09 11:00', '2026-11-09 12:00', 'Completed'),
(5, 5, 8, '2026-11-10 09:00', '2026-11-10 10:00', 'Completed'),
(1, 1, 5, '2026-11-11 10:00', '2026-11-11 11:00', 'Completed'),
(2, 2, 1, '2026-11-12 11:00', '2026-11-12 12:00', 'Completed'),
(3, 3, 3, '2026-11-13 09:00', '2026-11-13 10:00', 'Completed'),
(4, 4, 9, '2026-11-14 10:00', '2026-11-14 11:00', 'Completed'),
(5, 5, 7, '2026-11-15 11:00', '2026-11-15 12:00', 'Completed');

-- 8. CHARGING SESSIONS
INSERT INTO ChargingSession
(ReservationID, ActualStartTime, ActualEndTime, EnergyDelivered)
VALUES
(1, '2026-11-01 09:05', '2026-11-01 09:45', 20),
(2, '2026-11-02 10:05', '2026-11-02 10:50', 25),
(3, '2026-11-03 11:05', '2026-11-03 11:50', 30),
(4, '2026-11-04 09:05', '2026-11-04 09:45', 15),
(5, '2026-11-05 10:05', '2026-11-05 10:50', 18),
(6, '2026-11-06 12:05', '2026-11-06 12:45', 22),
(7, '2026-11-07 09:05', '2026-11-07 09:50', 28),
(8, '2026-11-08 10:05', '2026-11-08 10:50', 35),
(9, '2026-11-09 11:05', '2026-11-09 11:45', 16),
(10, '2026-11-10 09:05', '2026-11-10 09:50', 20),
(11, '2026-11-11 10:05', '2026-11-11 10:45', 24),
(12, '2026-11-12 11:05', '2026-11-12 11:50', 26),
(13, '2026-11-13 09:05', '2026-11-13 09:45', 32),
(14, '2026-11-14 10:05', '2026-11-14 10:50', 40),
(15, '2026-11-15 11:05', '2026-11-15 11:45', 19);

-- 9. INVOICES
INSERT INTO Invoice (SessionID, Amount, PaymentStatus) VALUES
(1, 360, 'Paid'),
(2, 500, 'Paid'),
(3, 570, 'Paid'),
(4, 264, 'Paid'),
(5, 198, 'Paid'),
(6, 440, 'Paid'),
(7, 476, 'Paid'),
(8, 770, 'Paid'),
(9, 304, 'Paid'),
(10, 260, 'Paid'),
(11, 456, 'Paid'),
(12, 520, 'Paid'),
(13, 640, 'Paid'),
(14, 880, 'Paid'),
(15, 209, 'Paid');
GO