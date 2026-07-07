# ==========================================================
# SMART TOLL PLAZA REVENUE SYSTEM
# Part 1
# Object Oriented Programming Project
# ==========================================================

from datetime import datetime

# ----------------------------------------------------------
# Base Class
# ----------------------------------------------------------
class Vehicle:

    def __init__(self, number, owner):
        self.number = number
        self.owner = owner

    def calculate_toll(self):
        return 0

    def vehicle_type(self):
        return "Vehicle"


# ----------------------------------------------------------
# Car Class
# ----------------------------------------------------------
class Car(Vehicle):

    def calculate_toll(self):
        return 100

    def vehicle_type(self):
        return "Car"


# ----------------------------------------------------------
# Bus Class
# ----------------------------------------------------------
class Bus(Vehicle):

    def calculate_toll(self):
        return 250

    def vehicle_type(self):
        return "Bus"


# ----------------------------------------------------------
# Truck Class
# ----------------------------------------------------------
class Truck(Vehicle):

    def calculate_toll(self):
        return 400

    def vehicle_type(self):
        return "Truck"


# ----------------------------------------------------------
# Bike Class
# ----------------------------------------------------------
class Bike(Vehicle):

    def calculate_toll(self):
        return 50

    def vehicle_type(self):
        return "Bike"


# ----------------------------------------------------------
# Emergency Vehicle
# ----------------------------------------------------------
class EmergencyVehicle(Vehicle):

    def calculate_toll(self):
        return 0

    def vehicle_type(self):
        return "Emergency"


# ----------------------------------------------------------
# Toll Plaza Class
# ----------------------------------------------------------
class TollPlaza:

    def __init__(self, plaza_name):

        self.plaza_name = plaza_name
        self.records = []
        self.total_revenue = 0

    # ------------------------------------------------------

    def add_vehicle(self, vehicle):

        fee = vehicle.calculate_toll()

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        record = {
            "number": vehicle.number,
            "owner": vehicle.owner,
            "type": vehicle.vehicle_type(),
            "fee": fee,
            "time": current_time
        }

        self.records.append(record)

        self.total_revenue += fee

        self.save_record(record)

        self.print_receipt(record)

    # ------------------------------------------------------

    def save_record(self, record):

        file = open("toll_records.txt", "a")

        file.write(
            record["number"] + "," +
            record["owner"] + "," +
            record["type"] + "," +
            str(record["fee"]) + "," +
            record["time"] + "\n"
        )

        file.close()

    # ------------------------------------------------------

    def print_receipt(self, record):

        print("\n================================")
        print(" SMART TOLL PLAZA RECEIPT")
        print("================================")
        print("Vehicle Number :", record["number"])
        print("Owner Name     :", record["owner"])
        print("Vehicle Type   :", record["type"])
        print("Toll Fee       : Rs.", record["fee"])
        print("Date & Time    :", record["time"])
        print("================================")
        
# ------------------------------------------------------
# More Methods of TollPlaza Class
# Paste this inside the TollPlaza class
# ------------------------------------------------------

    def show_records(self):

        if len(self.records) == 0:
            print("\nNo vehicle records found.")
            return

        print("\n========== VEHICLE RECORDS ==========")

        for record in self.records:

            print("------------------------------------")
            print("Vehicle Number :", record["number"])
            print("Owner Name     :", record["owner"])
            print("Vehicle Type   :", record["type"])
            print("Toll Fee       :", record["fee"])
            print("Date & Time    :", record["time"])

        print("------------------------------------")

    # --------------------------------------------------

    def search_vehicle(self, number):

        found = False

        for record in self.records:

            if record["number"] == number:

                print("\nVehicle Found")
                print("------------------------")
                print("Owner :", record["owner"])
                print("Type  :", record["type"])
                print("Fee   :", record["fee"])
                print("Time  :", record["time"])

                found = True
                break

        if not found:
            print("Vehicle not found.")

    # --------------------------------------------------

    def update_owner(self, number, new_owner):

        for record in self.records:

            if record["number"] == number:

                record["owner"] = new_owner

                print("Owner updated successfully.")
                return

        print("Vehicle not found.")

    # --------------------------------------------------

    def delete_vehicle(self, number):

        for record in self.records:

            if record["number"] == number:

                self.total_revenue -= record["fee"]

                self.records.remove(record)

                print("Vehicle deleted successfully.")
                return

        print("Vehicle not found.")

    # --------------------------------------------------

    def revenue_report(self):

        print("\n========== REVENUE REPORT ==========")
        print("Plaza Name      :", self.plaza_name)
        print("Vehicles Passed :", len(self.records))
        print("Total Revenue   : Rs.", self.total_revenue)

    # --------------------------------------------------

    def vehicle_summary(self):

        cars = 0
        buses = 0
        trucks = 0
        bikes = 0
        emergency = 0

        for record in self.records:

            if record["type"] == "Car":
                cars += 1

            elif record["type"] == "Bus":
                buses += 1

            elif record["type"] == "Truck":
                trucks += 1

            elif record["type"] == "Bike":
                bikes += 1

            elif record["type"] == "Emergency":
                emergency += 1

        print("\n========== VEHICLE SUMMARY ==========")
        print("Cars       :", cars)
        print("Buses      :", buses)
        print("Trucks     :", trucks)
        print("Bikes      :", bikes)
        print("Emergency  :", emergency)
        print("Total      :", len(self.records))

    # --------------------------------------------------

    def average_revenue(self):

        if len(self.records) == 0:

            print("Average Revenue : Rs. 0")

        else:

            average = self.total_revenue / len(self.records)

            print("Average Revenue Per Vehicle : Rs.",
                  round(average, 2))

    # --------------------------------------------------

    def highest_toll(self):

        if len(self.records) == 0:

            print("No records available.")
            return

        highest = self.records[0]

        for record in self.records:

            if record["fee"] > highest["fee"]:

                highest = record

        print("\nHighest Toll Collection")
        print("-------------------------")
        print("Vehicle :", highest["number"])
        print("Owner   :", highest["owner"])
        print("Type    :", highest["type"])
        print("Fee     :", highest["fee"])

    # --------------------------------------------------

    def load_previous_records(self):

        try:

            file = open("toll_records.txt", "r")

            print("\nPrevious Saved Records")
            print("-------------------------")

            for line in file:

                print(line.strip())

            file.close()

        except FileNotFoundError:

            print("No previous record file found.")
    # ==========================================================
# MAIN PROGRAM
# ==========================================================

def main():

    plaza = TollPlaza("National Smart Toll Plaza")

    while True:

        print("\n======================================")
        print(" SMART TOLL PLAZA REVENUE SYSTEM")
        print("======================================")
        print("1. Add Car")
        print("2. Add Bus")
        print("3. Add Truck")
        print("4. Add Bike")
        print("5. Add Emergency Vehicle")
        print("6. Show All Records")
        print("7. Search Vehicle")
        print("8. Update Owner")
        print("9. Delete Vehicle")
        print("10. Revenue Report")
        print("11. Vehicle Summary")
        print("12. Average Revenue")
        print("13. Highest Toll")
        print("14. Load Previous Records")
        print("15. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                number = input("Enter Car Number: ")
                owner = input("Enter Owner Name: ")

                vehicle = Car(number, owner)

                plaza.add_vehicle(vehicle)

            elif choice == "2":

                number = input("Enter Bus Number: ")
                owner = input("Enter Owner Name: ")

                vehicle = Bus(number, owner)

                plaza.add_vehicle(vehicle)

            elif choice == "3":

                number = input("Enter Truck Number: ")
                owner = input("Enter Owner Name: ")

                vehicle = Truck(number, owner)

                plaza.add_vehicle(vehicle)

            elif choice == "4":

                number = input("Enter Bike Number: ")
                owner = input("Enter Owner Name: ")

                vehicle = Bike(number, owner)

                plaza.add_vehicle(vehicle)

            elif choice == "5":

                number = input("Enter Emergency Vehicle Number: ")
                owner = input("Enter Department Name: ")

                vehicle = EmergencyVehicle(number, owner)

                plaza.add_vehicle(vehicle)

            elif choice == "6":

                plaza.show_records()

            elif choice == "7":

                number = input("Enter Vehicle Number: ")

                plaza.search_vehicle(number)

            elif choice == "8":

                number = input("Enter Vehicle Number: ")
                owner = input("Enter New Owner Name: ")

                plaza.update_owner(number, owner)

            elif choice == "9":

                number = input("Enter Vehicle Number: ")

                plaza.delete_vehicle(number)

            elif choice == "10":

                plaza.revenue_report()

            elif choice == "11":

                plaza.vehicle_summary()

            elif choice == "12":

                plaza.average_revenue()

            elif choice == "13":

                plaza.highest_toll()

            elif choice == "14":

                plaza.load_previous_records()

            elif choice == "15":

                print("\n================================")
                print(" Final Toll Plaza Report")
                print("================================")

                plaza.revenue_report()
                plaza.vehicle_summary()
                plaza.average_revenue()

                print("\nThank you for using the")
                print("Smart Toll Plaza Revenue System.")
                break

            else:

                print("Invalid choice. Please try again.")

        except Exception as error:

            print("An error occurred:", error)


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================

if __name__ == "__main__":

    main()