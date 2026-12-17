class ParkingSpot:
    def __init__(self, level, spot_id, spot_type):
        self.level = level
        self.spot_id = spot_id
        self.type = spot_type
        self.vehicle = None

    def occupy(self, vehicle):
        self.vehicle = vehicle

    def free(self):
        self.vehicle = None

    def is_available(self):
        return self.vehicle is None

