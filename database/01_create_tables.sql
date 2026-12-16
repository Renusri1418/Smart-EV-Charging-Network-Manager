
USE SmartEVChargingDB;
GO

CREATE TABLE Station (
    StationID INT IDENTITY(1,1) PRIMARY KEY,
    StationName VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    Address VARCHAR(255),
    Status VARCHAR(20) DEFAULT 'Active'
);

CREATE TABLE ConnectorType (
    ConnectorTypeID INT IDENTITY(1,1) PRIMARY KEY,
    ConnectorName VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Charger (
    ChargerID INT IDENTITY(1,1) PRIMARY KEY,
    StationID INT NOT NULL,
    ConnectorTypeID INT NOT NULL,
    PowerRating DECIMAL(8,2) NOT NULL,
    Status VARCHAR(20) DEFAULT 'Available',
    TariffPerKWh DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (StationID) REFERENCES Station(StationID),
    FOREIGN KEY (ConnectorTypeID) REFERENCES ConnectorType(ConnectorTypeID),
    CHECK (PowerRating > 0),
    CHECK (TariffPerKWh >= 0)
);

CREATE TABLE Driver (
    DriverID INT IDENTITY(1,1) PRIMARY KEY,
    DriverName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) NOT NULL UNIQUE,
    Phone VARCHAR(15),
    WalletBalance DECIMAL(12,2) DEFAULT 0,
    CHECK (WalletBalance >= 0)
);

CREATE TABLE Vehicle (
    VehicleID INT IDENTITY(1,1) PRIMARY KEY,
    DriverID INT NOT NULL,
    RegistrationNumber VARCHAR(20) NOT NULL UNIQUE,
    VehicleModel VARCHAR(100),
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID)
);

CREATE TABLE VehicleConnectorType (
    VehicleID INT NOT NULL,
    ConnectorTypeID INT NOT NULL,
    PRIMARY KEY (VehicleID, ConnectorTypeID),
    FOREIGN KEY (VehicleID) REFERENCES Vehicle(VehicleID),
    FOREIGN KEY (ConnectorTypeID) REFERENCES ConnectorType(ConnectorTypeID)
);

CREATE TABLE Reservation (
    ReservationID INT IDENTITY(1,1) PRIMARY KEY,
    DriverID INT NOT NULL,
    VehicleID INT NOT NULL,
    ChargerID INT NOT NULL,
    StartTime DATETIME2 NOT NULL,
    EndTime DATETIME2 NOT NULL,
    Status VARCHAR(20) DEFAULT 'Requested',
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID),
    FOREIGN KEY (VehicleID) REFERENCES Vehicle(VehicleID),
    FOREIGN KEY (ChargerID) REFERENCES Charger(ChargerID),
    CHECK (EndTime > StartTime)
);

CREATE TABLE ChargingSession (
    SessionID INT IDENTITY(1,1) PRIMARY KEY,
    ReservationID INT NOT NULL UNIQUE,
    ActualStartTime DATETIME2,
    ActualEndTime DATETIME2,
    EnergyDelivered DECIMAL(10,2) DEFAULT 0,
    FOREIGN KEY (ReservationID) REFERENCES Reservation(ReservationID),
    CHECK (EnergyDelivered >= 0)
);

CREATE TABLE Invoice (
    InvoiceID INT IDENTITY(1,1) PRIMARY KEY,
    SessionID INT NOT NULL UNIQUE,
    Amount DECIMAL(12,2) NOT NULL,
    InvoiceDate DATETIME2 DEFAULT SYSDATETIME(),
    PaymentStatus VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (SessionID) REFERENCES ChargingSession(SessionID),
    CHECK (Amount >= 0)
);
GO