# Smart EV Charging Network Manager

## 1. Project Overview

The **Smart EV Charging Network Manager** is a console-based application developed using Python, Microsoft SQL Server and MongoDB.

The system manages electric vehicle charging stations, chargers, drivers, vehicles, reservations, charging sessions and invoices.

It helps drivers find compatible charging facilities, reserve charging slots, manage wallet payments and track charging activities. Station operators can manage charging infrastructure and monitor system operations.

## 2. Project Objectives

- Manage EV charging stations and chargers.
- Register drivers and their electric vehicles.
- Search for available chargers based on city and connector type.
- Create and cancel charging reservations.
- Start and end charging sessions.
- Calculate invoices based on energy consumption.
- Process payments through driver wallets.
- Maintain activity logs using MongoDB.
- Generate operational and financial reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Microsoft SQL Server | Relational database |
| MongoDB | Activity logging |
| PyODBC | Python–SQL Server connectivity |
| PyMongo | Python–MongoDB connectivity |
| unittest | Unit testing |
| VS Code | Development environment |
| MongoDB Compass | MongoDB management |

## 4. Main Features

### Station Management
- Add, view, update and delete charging stations.
- Maintain station name, city, address and status.

### Charger Management
- Add, view, update and delete chargers.
- Maintain connector type, power rating, availability and tariff.
- Search available chargers by city and connector type.

### Driver Management
- Register and update driver details.
- View driver information.
- Add money to driver wallets.

### Vehicle Management
- Register and update vehicles.
- Associate vehicles with drivers.
- Configure supported connector types.

### Reservation Management
- Create charging reservations.
- View reservation details.
- Cancel reservations.
- Prevent overlapping reservations.

### Charging Session Management
- Start charging sessions using reservations.
- Record energy delivered.
- End charging sessions.
- Update charger and reservation statuses.

### Invoice Management
- Generate invoices based on energy consumed and charger tariff.
- Process payments using driver wallet balances.
- Prevent payments when wallet balances are insufficient.

### Reports
1. Station utilisation report.
2. Revenue by city report.
3. Drivers ranked by energy consumed.

### Activity Logs
MongoDB maintains activity records containing:
- Operation performed.
- Related record ID.
- Actor.
- Timestamp.
- Additional operation details.

The application supports searching logs by record ID and date range, along with aggregated operation counts.

## 5. Database Design

### SQL Server

Database name: `SmartEVChargingDB`

The relational database contains the following tables:

1. Station
2. ConnectorType
3. Charger
4. Driver
5. Vehicle
6. VehicleConnectorType
7. Reservation
8. ChargingSession
9. Invoice

The database uses primary keys, foreign keys and constraints to maintain data integrity.

The VehicleConnectorType table manages the many-to-many relationship between vehicles and connector types.

### MongoDB

Database name: `SmartEVChargingDB`

Collection name: `activity_logs`

MongoDB is used to maintain application activity logs separately from transactional data.

## 6. Business Rules

The application implements the following business rules:

1. A charger cannot have overlapping active reservations.
2. A vehicle can only reserve a charger with a compatible connector type.
3. A charger under maintenance cannot be reserved.
4. An invoice cannot be paid if the driver's wallet balance is insufficient.
5. Invoice amounts are calculated using:

   **Invoice Amount = Energy Delivered × Tariff per kWh**

6. A completed charging session is required before generating its invoice.
7. An already-paid invoice cannot be paid again.

## 7. Project Structure

```text
Smart-EV-Charging-Network-Manager/
│
├── dao/
│   ├── i_station_service.py
│   ├── i_charger_service.py
│   ├── i_driver_service.py
│   ├── i_vehicle_service.py
│   ├── i_reservation_service.py
│   ├── i_charging_session_service.py
│   ├── i_invoice_service.py
│   ├── station_service_impl.py
│   ├── charger_service_impl.py
│   ├── driver_service_impl.py
│   ├── vehicle_service_impl.py
│   ├── reservation_service_impl.py
│   ├── charging_session_service_impl.py
│   ├── invoice_service_impl.py
│   └── activity_logger.py
│
├── entity/
│   ├── station.py
│   ├── charger.py
│   ├── driver.py
│   ├── vehicle.py
│   ├── reservation.py
│   ├── charging_session.py
│   └── invoice.py
│
├── exception/
│   └── Custom exception classes
│
├── util/
│   ├── db_connection.py
│   ├── mongo_connection.py
│   └── property_util.py
│
├── database/
│   ├── 01_create_tables.sql
│   ├── 02_insert_sample_data.sql
│   └── 03_reports_and_views.sql
│
├── main/
│   └── app.py
│
├── tests/
│   └── Unit test files
│
├── db.properties
├── mongo.properties
├── requirements.txt
├── README.md
└── .gitignore
```

## 8. Installation and Setup

### Prerequisites

Install the following:

- Python 3.13
- Microsoft SQL Server
- SQL Server Management Studio
- MongoDB Community Server
- MongoDB Compass
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/Renusri1418/Smart-EV-Charging-Network-Manager.git
```

Navigate into the project:

```bash
cd Smart-EV-Charging-Network-Manager
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure SQL Server

Update `db.properties` with your SQL Server connection details.

Example:

```properties
server=localhost\SQLEXPRESS
database=SmartEVChargingDB
driver=ODBC Driver 18 for SQL Server
trusted_connection=yes
trust_server_certificate=yes
```

Execute the SQL scripts in the following order using SQL Server Management Studio:

1. `01_create_tables.sql`
2. `02_insert_sample_data.sql`
3. `03_reports_and_views.sql`

### Step 5: Configure MongoDB

Ensure MongoDB Community Server is running.

Update `mongo.properties`:

```properties
mongo_uri=mongodb://localhost:27017/
mongo_database=SmartEVChargingDB
mongo_collection=activity_logs
```

### Step 6: Run the Application

From the project root:

```bash
python -m main.app
```

## 9. Running Unit Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

The project has successfully completed **48 unit tests** in the current test suite.

## 10. Sample Application Menu

```text
SMART EV CHARGING NETWORK MANAGER

1. Station Management
2. Charger Management
3. Driver Management
4. Vehicle Management
5. Reservation Management
6. Charging Session Management
7. Invoice Management
8. Reports
9. Activity Logs
0. Exit
```

## 11. Assumptions and Limitations

- The application is designed as a console-based system.
- SQL Server stores structured and transactional information.
- MongoDB stores application activity logs.
- Drivers and vehicles must be registered before making reservations.
- Charging reservations depend on charger availability and connector compatibility.
- Payments are processed using the internal driver wallet.
- The application uses local database instances for development and testing.

## 12. AI Usage Disclosure

AI tools were used as development assistance during the project for understanding concepts, debugging, reviewing code and improving documentation.

The application implementation, testing, database configuration and integration were carried out as part of the project development process.

## 13. Future Enhancements

- Develop a graphical user interface.
- Integrate real-time charger availability.
- Add online payment gateway integration.
- Introduce notifications for reservations and charging completion.
- Add interactive analytics dashboards.
- Support multiple charging network operators.

## 14. Author

**Project:** Smart EV Charging Network Manager  
**Programming Language:** Python  
**Database:** Microsoft SQL Server and MongoDB  
**Application Type:** Console-Based Application
