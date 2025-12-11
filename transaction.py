"""
Transaction class representing a completed toll payment
"""
from datetime import datetime

class Transaction:
    """Represents a completed toll booth transaction"""
    
    def __init__(self, transaction_id, vehicle, amount_paid):
        """
        Initialize a transaction
        
        Args:
            transaction_id: Unique transaction identifier
            vehicle: Vehicle object
            amount_paid: Amount paid for toll
        """
        self.transaction_id = transaction_id
        self.vehicle_id = vehicle.vehicle_id
        self.vehicle_type = vehicle.vehicle_type
        self.license_plate = vehicle.license_plate
        self.amount_paid = amount_paid
        self.timestamp = datetime.now()
    
    def __str__(self):
        """String representation of the transaction"""
        time_str = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        return (f"Transaction #{self.transaction_id}: {self.license_plate} "
                f"({self.vehicle_type}) - ${self.amount_paid:.2f} at {time_str}")
    
    def __repr__(self):
        """Representation of the transaction"""
        return self.__str__()
    
    def to_dict(self):
        """Convert transaction to dictionary for reporting"""
        return {
            'transaction_id': self.transaction_id,
            'vehicle_id': self.vehicle_id,
            'vehicle_type': self.vehicle_type,
            'license_plate': self.license_plate,
            'amount_paid': self.amount_paid,
            'timestamp': self.timestamp
        }