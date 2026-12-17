from ParkingLot import ParkingLot
from Vehicle import Vehicle

LEVELS = {
    1: {
        "CAR": 3,
        "BIKE": 2
    },
    2: {
        "CAR": 2,
        "EV": 1
    }
}

RATES = {
    "BIKE": {
        "first_hour": 20,
        "per_hour": 10
    },
    "CAR": {
        "first_hour": 40,
        "per_hour": 30
    },
    "EV": {
        "first_hour": 50,
        "per_hour": 30,
        "charging_per_hour": 40
    }
}

events = [

    ("IN", "TN01AB1234", "CAR", "2026-12-16 08:05"),
    ("IN", "TN02CD5678", "BIKE", "2026-12-16 08:10"),
    ("IN", "TN03EF1111", "EV", "2026-12-16 08:20"),
    ("IN", "TN04GH2222", "CAR", "2026-12-16 08:30"),
    ("IN", "TN05JK3333", "CAR", "2026-12-16 08:45"),
    ("IN", "TN06LM4444", "CAR", "2026-12-16 09:00"),
    ("IN", "TN07NP5555", "CAR", "2026-12-16 09:10"),
    ("IN", "TN08QR6666", "CAR", "2026-12-16 09:15"),

    ("OUT", "TN02CD5678", "BIKE", "2026-12-16 10:40"),

    ("IN", "TN01AB1234", "CAR", "2026-12-16 10:45"),

    ("OUT", "TN09ZZ9999", "CAR", "2026-12-16 11:00"),

    ("OUT", "TN03EF1111", "EV", "2026-12-16 11:20"),

    ("OUT", "TN01AB1234", "CAR", "2026-12-16 12:05"),

    ("OUT", "TN04GH2222", "CAR", "2026-12-16 08:20")
]

parking_lot = ParkingLot(LEVELS, RATES)

parking_lot.process_events(events)

