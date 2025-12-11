"""
Queue implementation for managing vehicles waiting at the toll booth
"""

class Node:
    """Node class for the queue"""
    def __init__(self, data):
        self.data = data
        self.next = None

class VehicleQueue:
    """Queue data structure for managing vehicle line"""
    
    def __init__(self):
        """Initialize an empty queue"""
        self.front = None
        self.rear = None
        self.size = 0
    
    def is_empty(self):
        """Check if the queue is empty"""
        return self.front is None
    
    def enqueue(self, vehicle):
        """
        Add a vehicle to the rear of the queue
        
        Args:
            vehicle: Vehicle object to add
        """
        new_node = Node(vehicle)
        
        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        
        self.size += 1
        print(f"Vehicle added to queue: {vehicle.license_plate} ({vehicle.vehicle_type})")
    
    def dequeue(self):
        """
        Remove and return the vehicle at the front of the queue
        
        Returns:
            Vehicle object or None if queue is empty
        """
        if self.is_empty():
            print("Queue is empty!")
            return None
        
        vehicle = self.front.data
        self.front = self.front.next
        
        if self.front is None:
            self.rear = None
        
        self.size -= 1
        return vehicle
    
    def peek(self):
        """
        View the vehicle at the front without removing it
        
        Returns:
            Vehicle object or None if queue is empty
        """
        if self.is_empty():
            return None
        return self.front.data
    
    def get_size(self):
        """Get the number of vehicles in the queue"""
        return self.size
    
    def display(self):
        """Display all vehicles in the queue"""
        if self.is_empty():
            print("Queue is empty")
            return
        
        print(f"\n=== Vehicle Queue ({self.size} vehicles) ===")
        current = self.front
        position = 1
        
        while current:
            vehicle = current.data
            print(f"{position}. {vehicle.license_plate} - {vehicle.vehicle_type} - ${vehicle.get_toll_amount():.2f}")
            current = current.next
            position += 1
        print("=" * 40)
