"""
Vehicle class representing a vehicle at the toll booth
"""
from datetime import datetime

class Vehicle:
    """Represents a vehicle passing through the toll booth"""
    
    # Toll rates based on vehicle type
    TOLL_RATES = {
        'car': 5.00,
        'motorcycle': 3.00,
        'truck': 10.00,
        'bus': 8.00
    }
    
    def __init__(self, vehicle_id, vehicle_type, license_plate):
        """
        Initialize a vehicle
        
        Args:
            vehicle_id: Unique identifier for the vehicle
            vehicle_type: Type of vehicle (car, motorcycle, truck, bus)
            license_plate: License plate number
        """
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type.lower()
        self.license_plate = license_plate
        self.timestamp = datetime.now()
        
        # Validate vehicle type
        if self.vehicle_type not in self.TOLL_RATES:
            raise ValueError(f"Invalid vehicle type. Must be one of: {list(self.TOLL_RATES.keys())}")
    
    def get_toll_amount(self):
        """Get the toll amount for this vehicle type"""
        return self.TOLL_RATES[self.vehicle_type]
    
    def __str__(self):
        """String representation of the vehicle"""
        return f"Vehicle(ID: {self.vehicle_id}, Type: {self.vehicle_type}, Plate: {self.license_plate})"
    
    def __repr__(self):
        """Representation of the vehicle"""
        return self.__str__()