from entity.station import Station
from dao.station_service_impl import StationServiceImpl
from dao.charger_service_impl import ChargerServiceImpl
from dao.driver_service_impl import DriverServiceImpl
from dao.vehicle_service_impl import VehicleServiceImpl
from dao.reservation_service_impl import ReservationServiceImpl
from dao.charging_session_service_impl import ChargingSessionServiceImpl
from dao.invoice_service_impl import InvoiceServiceImpl
from dao.activity_logger import ActivityLogger


class EVChargingApplication:

    def __init__(self):
        self.station_service = StationServiceImpl()
        self.charger_service = ChargerServiceImpl()
        self.driver_service = DriverServiceImpl()
        self.vehicle_service = VehicleServiceImpl()
        self.reservation_service = ReservationServiceImpl()
        self.session_service = ChargingSessionServiceImpl()
        self.invoice_service = InvoiceServiceImpl()

    def display_menu(self):
        print("\n========== SMART EV CHARGING NETWORK ==========")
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
        print("================================================")

    def run(self):
        print("\nWelcome to Smart EV Charging Network Manager!")

        while True:
            self.display_menu()

            choice = input("Enter your choice: ").strip()

            try:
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
                    print("Thank you for using Smart EV Charging!")
                    break

                else:
                    print("Invalid choice. Please try again.")

            except Exception as error:
                print("Operation failed:", error)


    def station_menu(self):

        while True:
            print("\n========== STATION MANAGEMENT ==========")
            print("1. View all stations")
            print("2. Search station by ID")
            print("3. Add station")
            print("4. Update station")
            print("5. Delete station")
            print("0. Back")

            choice = input("Enter choice: ").strip()

            try:
                if choice == "1":
                    stations = self.station_service.get_all_stations()

                    for station in stations:
                        print(
                            station.station_id,
                            station.station_name,
                            station.city,
                            station.address,
                            station.status
                        )

                elif choice == "2":
                    station_id = int(input("Enter station ID: "))
                    station = self.station_service.get_station(station_id)

                    print("Station ID:", station.station_id)
                    print("Name:", station.station_name)
                    print("City:", station.city)
                    print("Address:", station.address)
                    print("Status:", station.status)

                elif choice == "3":
                    name = input("Enter station name: ")
                    city = input("Enter city: ")
                    address = input("Enter address: ")

                    station = Station(
                        station_name=name,
                        city=city,
                        address=address,
                        status="Active"
                    )

                    station_id = self.station_service.add_station(station)
                    print("Station added successfully! ID:", station_id)

                elif choice == "4":
                    station_id = int(input("Enter station ID: "))

                    station = self.station_service.get_station(station_id)

                    name = input("Enter new name: ")
                    city = input("Enter new city: ")
                    address = input("Enter new address: ")
                    status = input("Enter status (Active/Inactive): ")

                    station.station_name = name
                    station.city = city
                    station.address = address
                    station.status = status

                    self.station_service.update_station(station)
                    print("Station updated successfully!")

                elif choice == "5":
                    station_id = int(input("Enter station ID: "))

                    self.station_service.delete_station(station_id)
                    print("Station deleted successfully!")

                elif choice == "0":
                    break

                else:
                    print("Invalid choice. Try again.")

            except ValueError:
                print("Please enter a valid number.")

            except Exception as error:
                print("Error:", error)


    def charger_menu(self):
        print("\nCharger Management")
        print("1. View all chargers")
        print("2. Search chargers by city and connector")
        print("3. Add charger")
        print("4. Update charger")
        print("5. Delete charger")
        print("0. Back")

    def driver_menu(self):
        print("\nDriver Management")
        print("1. View all drivers")
        print("2. Search driver")
        print("3. Register driver")
        print("4. Update driver")
        print("5. Add wallet balance")
        print("0. Back")

    def vehicle_menu(self):
        print("\nVehicle Management")
        print("1. View all vehicles")
        print("2. Search vehicle")
        print("3. Register vehicle")
        print("4. Update vehicle")
        print("5. Delete vehicle")
        print("6. Set supported connectors")
        print("0. Back")

    def reservation_menu(self):
        print("\nReservation Management")
        print("1. View all reservations")
        print("2. Search reservation")
        print("3. Create reservation")
        print("4. Cancel reservation")
        print("0. Back")

    def session_menu(self):
        print("\nCharging Session Management")
        print("1. View all sessions")
        print("2. Start charging session")
        print("3. End charging session")
        print("0. Back")

    def invoice_menu(self):
        print("\nInvoice Management")
        print("1. View all invoices")
        print("2. View invoice")
        print("3. Generate invoice")
        print("4. Pay invoice")
        print("0. Back")

    def reports_menu(self):
        print("\nReports")
        print("1. Station utilisation")
        print("2. Revenue by city")
        print("3. Drivers ranked by energy consumed")
        print("0. Back")

    def activity_logs_menu(self):
        print("\nMongoDB Activity Logs")
        print("1. Search logs by record ID")
        print("2. Search logs by date range")
        print("3. Count operations by type")
        print("0. Back")


if __name__ == "__main__":
    application = EVChargingApplication()
    application.run()
