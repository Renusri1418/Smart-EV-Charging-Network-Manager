
from datetime import datetime, date, time, timedelta
from decimal import Decimal

from dao.station_service_impl import StationServiceImpl
from dao.charger_service_impl import ChargerServiceImpl
from dao.driver_service_impl import DriverServiceImpl
from dao.vehicle_service_impl import VehicleServiceImpl
from dao.reservation_service_impl import ReservationServiceImpl
from dao.charging_session_service_impl import ChargingSessionServiceImpl
from dao.invoice_service_impl import InvoiceServiceImpl
from dao.activity_logger import ActivityLogger

from entity.station import Station
from entity.charger import Charger
from entity.driver import Driver
from entity.vehicle import Vehicle
from entity.reservation import Reservation

from util.db_connection import DBConnection


class EVChargingApplication:

    def __init__(self):
        self.station_service = StationServiceImpl()
        self.charger_service = ChargerServiceImpl()
        self.driver_service = DriverServiceImpl()
        self.vehicle_service = VehicleServiceImpl()
        self.reservation_service = ReservationServiceImpl()
        self.session_service = ChargingSessionServiceImpl()
        self.invoice_service = InvoiceServiceImpl()

    # --------------------------------------------------
    # COMMON HELPER METHODS
    # --------------------------------------------------

    @staticmethod
    def read_int(message):
        return int(input(message))

    @staticmethod
    def read_decimal(message):
        return Decimal(input(message))

    @staticmethod
    def read_datetime(message):
        value = input(message)
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")

    @staticmethod
    def print_items(items):
        if not items:
            print("\nNo records found.")
            return

        for item in items:
            print(item.__dict__)

    @staticmethod
    def print_item(item):
        print(item.__dict__)

    @staticmethod
    def show_connector_types():
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT ConnectorTypeID, ConnectorName
                FROM ConnectorType
                ORDER BY ConnectorTypeID
            """)

            rows = cursor.fetchall()

            print("\nAvailable Connector Types")
            for row in rows:
                print(f"{row[0]} - {row[1]}")

        finally:
            connection.close()

    # --------------------------------------------------
    # MAIN MENU
    # --------------------------------------------------

    def display_menu(self):
        print("\n==========================================")
        print("       SMART EV CHARGING NETWORK")
        print("                MANAGER")
        print("==========================================")
        print("1. Station Management")
        print("2. Charger Management")
        print("3. Driver Management")
        print("4. Vehicle Management")
        print("5. Reservation Management")
        print("6. Charging Session Management")
        print("7. Invoice Management")
        print("8. Reports")
        print("9. Activity Logs")
        print("0. Exit")
        print("==========================================")

    def run(self):
        while True:
            try:
                self.display_menu()
                choice = input("Enter your choice: ")

                if choice == "1":
                    self.station_menu()

                elif choice == "2":
                    self.charger_menu()

                elif choice == "3":
                    self.driver_menu()

                elif choice == "4":
                    self.vehicle_menu()

                elif choice == "5":
                    self.reservation_menu()

                elif choice == "6":
                    self.session_menu()

                elif choice == "7":
                    self.invoice_menu()

                elif choice == "8":
                    self.reports_menu()

                elif choice == "9":
                    self.activity_logs_menu()

                elif choice == "0":
                    print("\nThank you for using Smart EV Charging Network Manager!")
                    break

                else:
                    print("\nInvalid choice. Please try again.")

            except Exception as error:
                print(f"\nError: {error}")

    # --------------------------------------------------
    # 1. STATION MANAGEMENT
    # --------------------------------------------------

    def station_menu(self):
        while True:
            print("\n---------- STATION MANAGEMENT ----------")
            print("1. View All Stations")
            print("2. View Station by ID")
            print("3. Add Station")
            print("4. Update Station")
            print("5. Delete Station")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    stations = self.station_service.get_all_stations()
                    self.print_items(stations)

                elif choice == "2":
                    station_id = self.read_int("Enter Station ID: ")
                    station = self.station_service.get_station(station_id)
                    self.print_item(station)

                elif choice == "3":
                    name = input("Enter Station Name: ")
                    city = input("Enter City: ")
                    address = input("Enter Address: ")

                    station = Station(
                        None, name, city, address, "Active"
                    )

                    result = self.station_service.add_station(station)
                    print(f"Station added successfully. ID: {result}")

                elif choice == "4":
                    station_id = self.read_int("Enter Station ID: ")
                    name = input("Enter New Station Name: ")
                    city = input("Enter New City: ")
                    address = input("Enter New Address: ")
                    status = input("Enter Status (Active/Inactive): ")

                    station = Station(
                        station_id, name, city, address, status
                    )

                    self.station_service.update_station(station)
                    print("Station updated successfully.")

                elif choice == "5":
                    station_id = self.read_int("Enter Station ID: ")
                    self.station_service.delete_station(station_id)
                    print("Station deleted successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Station operation failed: {error}")

    # --------------------------------------------------
    # 2. CHARGER MANAGEMENT
    # --------------------------------------------------

    def charger_menu(self):
        while True:
            print("\n---------- CHARGER MANAGEMENT ----------")
            print("1. View All Chargers")
            print("2. View Charger by ID")
            print("3. Search Chargers by City and Connector")
            print("4. Add Charger")
            print("5. Update Charger")
            print("6. Delete Charger")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    chargers = self.charger_service.get_all_chargers()
                    self.print_items(chargers)

                elif choice == "2":
                    charger_id = self.read_int("Enter Charger ID: ")
                    charger = self.charger_service.get_charger(charger_id)
                    self.print_item(charger)

                elif choice == "3":
                    city = input("Enter City: ")
                    connector = input("Enter Connector Name: ")

                    chargers = self.charger_service.search_chargers(
                        city, connector
                    )
                    self.print_items(chargers)

                elif choice == "4":
                    station_id = self.read_int("Enter Station ID: ")

                    self.show_connector_types()
                    connector_id = self.read_int(
                        "Enter Connector Type ID: "
                    )

                    power = self.read_decimal("Enter Power Rating: ")
                    tariff = self.read_decimal("Enter Tariff per kWh: ")

                    charger = Charger(
                        None,
                        station_id,
                        connector_id,
                        power,
                        "Available",
                        tariff
                    )

                    result = self.charger_service.add_charger(charger)
                    print(f"Charger added successfully. ID: {result}")

                elif choice == "5":
                    charger_id = self.read_int("Enter Charger ID: ")
                    station_id = self.read_int("Enter Station ID: ")

                    self.show_connector_types()
                    connector_id = self.read_int(
                        "Enter Connector Type ID: "
                    )

                    power = self.read_decimal("Enter Power Rating: ")
                    status = input(
                        "Enter Status (Available/Occupied/Maintenance): "
                    )
                    tariff = self.read_decimal("Enter Tariff per kWh: ")

                    charger = Charger(
                        charger_id,
                        station_id,
                        connector_id,
                        power,
                        status,
                        tariff
                    )

                    self.charger_service.update_charger(charger)
                    print("Charger updated successfully.")

                elif choice == "6":
                    charger_id = self.read_int("Enter Charger ID: ")
                    self.charger_service.delete_charger(charger_id)
                    print("Charger deleted successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Charger operation failed: {error}")

    # --------------------------------------------------
    # 3. DRIVER MANAGEMENT
    # --------------------------------------------------

    def driver_menu(self):
        while True:
            print("\n---------- DRIVER MANAGEMENT ----------")
            print("1. View All Drivers")
            print("2. View Driver by ID")
            print("3. Register Driver")
            print("4. Update Driver")
            print("5. Add Money to Wallet")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    drivers = self.driver_service.get_all_drivers()
                    self.print_items(drivers)

                elif choice == "2":
                    driver_id = self.read_int("Enter Driver ID: ")
                    driver = self.driver_service.get_driver(driver_id)
                    self.print_item(driver)

                elif choice == "3":
                    name = input("Enter Driver Name: ")
                    email = input("Enter Email: ")
                    phone = input("Enter Phone: ")
                    balance = self.read_decimal(
                        "Enter Initial Wallet Balance: "
                    )

                    driver = Driver(
                        None, name, email, phone, balance
                    )

                    result = self.driver_service.add_driver(driver)
                    print(f"Driver registered successfully. ID: {result}")

                elif choice == "4":
                    driver_id = self.read_int("Enter Driver ID: ")
                    name = input("Enter Driver Name: ")
                    email = input("Enter Email: ")
                    phone = input("Enter Phone: ")

                    driver = Driver(
                        driver_id, name, email, phone
                    )

                    self.driver_service.update_driver(driver)
                    print("Driver updated successfully.")

                elif choice == "5":
                    driver_id = self.read_int("Enter Driver ID: ")
                    amount = self.read_decimal("Enter Amount to Add: ")

                    self.driver_service.update_wallet(
                        driver_id, amount
                    )
                    print("Wallet updated successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Driver operation failed: {error}")

    # --------------------------------------------------
    # 4. VEHICLE MANAGEMENT
    # --------------------------------------------------

    def vehicle_menu(self):
        while True:
            print("\n---------- VEHICLE MANAGEMENT ----------")
            print("1. View All Vehicles")
            print("2. View Vehicle by ID")
            print("3. Register Vehicle")
            print("4. Update Vehicle")
            print("5. Delete Vehicle")
            print("6. Set Vehicle Connector Types")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    vehicles = self.vehicle_service.get_all_vehicles()
                    self.print_items(vehicles)

                elif choice == "2":
                    vehicle_id = self.read_int("Enter Vehicle ID: ")
                    vehicle = self.vehicle_service.get_vehicle(vehicle_id)
                    self.print_item(vehicle)

                elif choice == "3":
                    driver_id = self.read_int("Enter Driver ID: ")
                    registration = input("Enter Registration Number: ")
                    model = input("Enter Vehicle Model: ")

                    vehicle = Vehicle(
                        None,
                        driver_id,
                        registration,
                        model
                    )

                    result = self.vehicle_service.add_vehicle(vehicle)
                    print(f"Vehicle registered successfully. ID: {result}")

                elif choice == "4":
                    vehicle_id = self.read_int("Enter Vehicle ID: ")
                    driver_id = self.read_int("Enter Driver ID: ")
                    registration = input("Enter Registration Number: ")
                    model = input("Enter Vehicle Model: ")

                    vehicle = Vehicle(
                        vehicle_id,
                        driver_id,
                        registration,
                        model
                    )

                    self.vehicle_service.update_vehicle(vehicle)
                    print("Vehicle updated successfully.")

                elif choice == "5":
                    vehicle_id = self.read_int("Enter Vehicle ID: ")
                    self.vehicle_service.delete_vehicle(vehicle_id)
                    print("Vehicle deleted successfully.")

                elif choice == "6":
                    vehicle_id = self.read_int("Enter Vehicle ID: ")

                    self.show_connector_types()

                    ids = input(
                        "Enter Connector Type IDs separated by commas: "
                    )

                    connector_ids = [
                        int(value.strip())
                        for value in ids.split(",")
                        if value.strip()
                    ]

                    self.vehicle_service.set_vehicle_connectors(
                        vehicle_id, connector_ids
                    )

                    print("Vehicle connectors updated successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Vehicle operation failed: {error}")

    # --------------------------------------------------
    # 5. RESERVATION MANAGEMENT
    # --------------------------------------------------

    def reservation_menu(self):
        while True:
            print("\n---------- RESERVATION MANAGEMENT ----------")
            print("1. View All Reservations")
            print("2. View Reservation by ID")
            print("3. Create Reservation")
            print("4. Cancel Reservation")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    reservations = (
                        self.reservation_service.get_all_reservations()
                    )
                    self.print_items(reservations)

                elif choice == "2":
                    reservation_id = self.read_int(
                        "Enter Reservation ID: "
                    )

                    reservation = (
                        self.reservation_service.get_reservation(
                            reservation_id
                        )
                    )

                    self.print_item(reservation)

                elif choice == "3":
                    driver_id = self.read_int("Enter Driver ID: ")
                    vehicle_id = self.read_int("Enter Vehicle ID: ")
                    charger_id = self.read_int("Enter Charger ID: ")

                    print(
                        "Enter date/time in format: "
                        "YYYY-MM-DD HH:MM:SS"
                    )

                    start_time = self.read_datetime(
                        "Enter Start Time: "
                    )
                    end_time = self.read_datetime(
                        "Enter End Time: "
                    )

                    reservation = Reservation(
                        None,
                        driver_id,
                        vehicle_id,
                        charger_id,
                        start_time,
                        end_time,
                        "Requested"
                    )

                    result = self.reservation_service.create_reservation(
                        reservation
                    )

                    print(f"Reservation created successfully. ID: {result}")

                elif choice == "4":
                    reservation_id = self.read_int(
                        "Enter Reservation ID: "
                    )

                    self.reservation_service.cancel_reservation(
                        reservation_id
                    )

                    print("Reservation cancelled successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Reservation operation failed: {error}")

    # --------------------------------------------------
    # 6. CHARGING SESSION MANAGEMENT
    # --------------------------------------------------

    def session_menu(self):
        while True:
            print("\n---------- CHARGING SESSION MANAGEMENT ----------")
            print("1. View All Sessions")
            print("2. View Session by ID")
            print("3. Start Charging Session")
            print("4. End Charging Session")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    sessions = self.session_service.get_all_sessions()
                    self.print_items(sessions)

                elif choice == "2":
                    session_id = self.read_int("Enter Session ID: ")
                    session = self.session_service.get_session(session_id)
                    self.print_item(session)

                elif choice == "3":
                    reservation_id = self.read_int(
                        "Enter Reservation ID: "
                    )

                    result = self.session_service.start_session(
                        reservation_id
                    )

                    print(f"Charging session started. ID: {result}")

                elif choice == "4":
                    session_id = self.read_int("Enter Session ID: ")
                    energy = self.read_decimal(
                        "Enter Energy Delivered (kWh): "
                    )

                    self.session_service.end_session(
                        session_id, energy
                    )

                    print("Charging session ended successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Charging session operation failed: {error}")

    # --------------------------------------------------
    # 7. INVOICE MANAGEMENT
    # --------------------------------------------------

    def invoice_menu(self):
        while True:
            print("\n---------- INVOICE MANAGEMENT ----------")
            print("1. View All Invoices")
            print("2. View Invoice by ID")
            print("3. Generate Invoice")
            print("4. Pay Invoice")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    invoices = self.invoice_service.get_all_invoices()
                    self.print_items(invoices)

                elif choice == "2":
                    invoice_id = self.read_int("Enter Invoice ID: ")
                    invoice = self.invoice_service.get_invoice(invoice_id)
                    self.print_item(invoice)

                elif choice == "3":
                    session_id = self.read_int("Enter Session ID: ")

                    result = self.invoice_service.generate_invoice(
                        session_id
                    )

                    print(f"Invoice generated successfully. ID: {result}")

                elif choice == "4":
                    invoice_id = self.read_int("Enter Invoice ID: ")

                    self.invoice_service.pay_invoice(invoice_id)

                    print("Invoice paid successfully.")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Invoice operation failed: {error}")

    # --------------------------------------------------
    # 8. REPORTS
    # --------------------------------------------------

    def execute_report(self, query):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()
            cursor.execute(query)

            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()

            if not rows:
                print("\nNo report data available.")
                return

            print("\n" + " | ".join(columns))
            print("-" * 90)

            for row in rows:
                print(" | ".join(str(value) for value in row))

        finally:
            connection.close()

    def reports_menu(self):
        while True:
            print("\n---------- REPORTS ----------")
            print("1. Station Utilisation Report")
            print("2. Revenue by City Report")
            print("3. Drivers Ranked by Energy Consumed")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    query = """
                        SELECT *
                        FROM vw_StationUtilisation
                        ORDER BY UtilisationPercentage DESC
                    """

                    self.execute_report(query)

                elif choice == "2":
                    query = """
                        SELECT
                            s.City,
                            SUM(i.Amount) AS TotalRevenue
                        FROM Invoice i
                        JOIN ChargingSession cs
                            ON i.SessionID = cs.SessionID
                        JOIN Reservation r
                            ON cs.ReservationID = r.ReservationID
                        JOIN Charger c
                            ON r.ChargerID = c.ChargerID
                        JOIN Station s
                            ON c.StationID = s.StationID
                        WHERE i.PaymentStatus = 'Paid'
                        GROUP BY s.City
                        ORDER BY TotalRevenue DESC
                    """

                    self.execute_report(query)

                elif choice == "3":
                    query = """
                        SELECT
                            d.DriverID,
                            d.DriverName,
                            SUM(cs.EnergyDelivered)
                                AS TotalEnergyConsumed
                        FROM Driver d
                        JOIN Reservation r
                            ON d.DriverID = r.DriverID
                        JOIN ChargingSession cs
                            ON r.ReservationID = cs.ReservationID
                        GROUP BY d.DriverID, d.DriverName
                        ORDER BY TotalEnergyConsumed DESC
                    """

                    self.execute_report(query)

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Report generation failed: {error}")

    # --------------------------------------------------
    # 9. ACTIVITY LOGS
    # --------------------------------------------------

    @staticmethod
    def display_logs(logs):
        if not logs:
            print("\nNo activity logs found.")
            return

        for log in logs:
            print("\n-----------------------------------")
            print("Operation:", log.get("operation"))
            print("Record ID:", log.get("record_id"))
            print("Actor:", log.get("actor"))
            print("Timestamp:", log.get("timestamp"))
            print("Details:", log.get("details"))

    def activity_logs_menu(self):
        while True:
            print("\n---------- ACTIVITY LOGS ----------")
            print("1. Search Logs by Record ID")
            print("2. Search Logs by Date Range")
            print("3. Activity Counts by Operation")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    record_id = input("Enter Record ID: ")

                    logs = ActivityLogger.get_logs_by_record(
                        record_id
                    )

                    self.display_logs(logs)

                elif choice == "2":
                    print("Enter dates in YYYY-MM-DD format.")

                    start_value = input("Enter Start Date: ")
                    end_value = input("Enter End Date: ")

                    start_date = datetime.combine(
                        date.fromisoformat(start_value),
                        time.min
                    )

                    end_date = datetime.combine(
                        date.fromisoformat(end_value),
                        time.max
                    )

                    logs = ActivityLogger.get_logs_by_date(
                        start_date, end_date
                    )

                    self.display_logs(logs)

                elif choice == "3":
                    counts = ActivityLogger.get_operation_counts()

                    print("\nActivity Counts")
                    print("------------------------------")

                    for item in counts:
                        print(
                            f"{item['_id']} : {item['total']}"
                        )

                elif choice == "0":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Activity log operation failed: {error}")


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    application = EVChargingApplication()
    application.run()
