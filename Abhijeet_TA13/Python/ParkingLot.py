import math
from datetime import datetime
from ParkingSpot import ParkingSpot
from Vehicle import Vehicle


class ParkingLot:

    def __init__(self, levels, rates):
        self.levels = levels
        self.rates = rates
        self.spots = []
        self.active_tickets = {}
        self.revenue = {
            "CAR": 0,
            "BIKE": 0,
            "EV": 0
        }

        for level in levels:
            for vehicle_type in levels[level]:
                count = levels[level][vehicle_type]
                for number in range(1, count + 1):
                    spot_id = (
                        f"L{level}-{vehicle_type}-{number}"
                    )
                    spot = ParkingSpot(
                        level,
                        spot_id,
                        vehicle_type
                    )
                    self.spots.append(spot)

    def park_vehicle(self, vehicle, time):

        if vehicle.number in self.active_tickets:
            print(vehicle.number, "is already inside")
            return

        if vehicle.type not in self.rates:
            print("Invalid vehicle type")
            return

        try:
            entry_time = datetime.strptime(
                time, "%Y-%m-%d %H:%M"
            )

        except ValueError:
            print("Invalid entry time")
            return

        available_spot = None

        for spot in self.spots:
            if (spot.type == vehicle.type and spot.is_available()):
                available_spot = spot
                break

        if available_spot is None:
            print("No parking space available")
            return

        available_spot.occupy(vehicle)

        ticket = {
            "vehicle": vehicle,
            "spot": available_spot,
            "entry_time": entry_time
        }

        self.active_tickets[vehicle.number] = ticket

        print(
            vehicle.number,
            "parked successfully in",
            available_spot.spot_id
        )


    def calculate_fee(self, vehicle, entry_time, exit_time):
        duration = exit_time - entry_time
        hours = duration.total_seconds() / 3600
        charged_hours = max(1, math.ceil(hours))
        rate = self.rates[vehicle.type]

        if charged_hours == 1:
            fee = rate["first_hour"]
        else:
            fee = (
                rate["first_hour"]
                + (charged_hours - 1) * rate["per_hour"]
            )

        if vehicle.type == "EV":
            fee += (
                charged_hours
                * rate["charging_per_hour"]
            )
        return fee


    def exit_vehicle(self, number, time):

        if number not in self.active_tickets:

            print(number, "is not inside the parking lot")
            return

        ticket = self.active_tickets[number]

        vehicle = ticket["vehicle"]
        spot = ticket["spot"]
        entry_time = ticket["entry_time"]

        try:
            exit_time = datetime.strptime(
                time, "%Y-%m-%d %H:%M"
            )

        except ValueError:
            print("Invalid exit time")
            return

        if exit_time < entry_time:
            print("Exit time cannot be before entry time")
            return

        fee = self.calculate_fee(
            vehicle,
            entry_time,
            exit_time
        )

        self.revenue[vehicle.type] += fee

        spot.free()

        del self.active_tickets[number]

        print(
            number,
            "exited successfully. Parking fee: Rs",
            fee
        )

    def process_events(self, events):

        print("\n========== PARKING EVENTS ==========\n")

        for event in events:

            action = event[0]
            number = event[1]
            vehicle_type = event[2]
            time = event[3]

            if action == "IN":
                vehicle = Vehicle(number, vehicle_type)
                self.park_vehicle(vehicle, time)
            elif action == "OUT":
                self.exit_vehicle(number, time)
            else:
                print("Invalid parking event")
