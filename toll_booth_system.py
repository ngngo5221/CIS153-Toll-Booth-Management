"""
Main Toll Booth Management System
"""
from vehicle import Vehicle
from vehicle_queue import VehicleQueue
from transaction import Transaction
from transaction_list import TransactionList
from selection_sort import SelectionSort

class TollBoothSystem:
    """Main system to manage toll booth operations"""
    
    def __init__(self, booth_name="Main Toll Booth"):
        """
        Initialize the toll booth system
        
        Args:
            booth_name: Name of the toll booth
        """
        self.booth_name = booth_name
        self.vehicle_queue = VehicleQueue()
        self.transaction_list = TransactionList()
        self.transaction_counter = 1
        self.vehicle_counter = 1
    
    def add_vehicle_to_queue(self, vehicle_type, license_plate):
        """
        Add a new vehicle to the waiting queue
        
        Args:
            vehicle_type: Type of vehicle (car, motorcycle, truck, bus)
            license_plate: License plate number
        """
        try:
            vehicle = Vehicle(self.vehicle_counter, vehicle_type, license_plate)
            self.vehicle_queue.enqueue(vehicle)
            self.vehicle_counter += 1
        except ValueError as e:
            print(f"Error: {e}")
    
    def process_next_vehicle(self):
        """
        Process the next vehicle in the queue
        Records the transaction and removes vehicle from queue
        """
        vehicle = self.vehicle_queue.dequeue()
        
        if vehicle is None:
            print("No vehicles in queue to process")
            return
        
        # Calculate toll amount
        amount = vehicle.get_toll_amount()
        
        # Create transaction record
        transaction = Transaction(self.transaction_counter, vehicle, amount)
        self.transaction_list.append(transaction)
        self.transaction_counter += 1
        
        # Display processing info
        print(f"\n{'='*50}")
        print(f"🚗 Processing: {vehicle.license_plate}")
        print(f"   Vehicle Type: {vehicle.vehicle_type.upper()}")
        print(f"   Amount Charged: ${amount:.2f}")
        print(f"   Transaction ID: {transaction.transaction_id}")
        print(f"{'='*50}\n")
    
    def view_queue(self):
        """Display all vehicles currently in the queue"""
        self.vehicle_queue.display()
    
    def view_recent_transactions(self, n=10):
        """
        View recent transactions
        
        Args:
            n: Number of recent transactions to display
        """
        self.transaction_list.display_backward(n)
    
    def view_all_transactions(self):
        """View all transactions from oldest to newest"""
        self.transaction_list.display_forward()
    
    def generate_revenue_report(self):
        """Generate revenue report"""
        print(f"\n{'='*60}")
        print(f"REVENUE REPORT - {self.booth_name}")
        print(f"{'='*60}")
        
        total_revenue = self.transaction_list.get_total_revenue()
        total_transactions = self.transaction_list.get_size()
        
        print(f"Total Transactions: {total_transactions}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        
        if total_transactions > 0:
            avg_transaction = total_revenue / total_transactions
            print(f"Average Transaction: ${avg_transaction:.2f}")
        
        # Revenue by vehicle type
        revenue_by_type = self.transaction_list.get_revenue_by_vehicle_type()
        
        if revenue_by_type:
            print(f"\n--- Revenue by Vehicle Type ---")
            for vehicle_type, amount in sorted(revenue_by_type.items()):
                percentage = (amount / total_revenue * 100) if total_revenue > 0 else 0
                print(f"  {vehicle_type.capitalize():12s}: ${amount:8.2f} ({percentage:5.1f}%)")
        
        print(f"{'='*60}\n")
    
    def generate_sorted_reports(self):
        """Generate sorted transaction reports"""
        transactions = self.transaction_list.get_all_transactions()
        
        if not transactions:
            print("No transactions to sort")
            return
        
        # Sort by amount (highest first)
        sorted_by_amount = SelectionSort.sort_by_amount(transactions, ascending=False)
        SelectionSort.display_sorted_transactions(
            sorted_by_amount[:10], 
            "Top 10 Transactions by Amount"
        )

    def get_statistics(self):
        """Display system statistics"""
        print(f"\n{'='*60}")
        print(f"SYSTEM STATISTICS - {self.booth_name}")
        print(f"{'='*60}")
        print(f"Vehicles in Queue: {self.vehicle_queue.get_size()}")
        print(f"Total Transactions: {self.transaction_list.get_size()}")
        print(f"Total Revenue: ${self.transaction_list.get_total_revenue():.2f}")
        print(f"{'='*60}\n")
