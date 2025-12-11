"""
Stores transaction records so we can look forward and backward
"""

class DLLNode:
    """
    A node in the double linked list
    Each node holds:
    - data (the transaction)
    - next (pointer to next node)
    - prev (pointer to previous node)
    """
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class TransactionList:
    """Double Linked List to store all transactions"""
    
    def __init__(self):
        """Start with an empty list"""
        self.head = None  # First node
        self.tail = None  # Last node
        self.size = 0     # How many transactions
    
    def is_empty(self):
        """Check if list is empty"""
        return self.head is None
    
    def append(self, transaction):
        """
        Add a transaction to the END of the list
        This is what we use when processing vehicles
        """
        # Create a new node (box) for this transaction
        new_node = DLLNode(transaction)
        
        # If list is empty, this is the first node
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            # Connect new node to the end
            new_node.prev = self.tail  # New node points back to old tail
            self.tail.next = new_node  # Old tail points forward to new node
            self.tail = new_node       # New node becomes the new tail
        
        self.size += 1
    
    def get_all_transactions(self):
        """
        Get all transactions as a list
        Goes from oldest (head) to newest (tail)
        """
        transactions = []
        current = self.head
        
        # Walk through the list from head to tail
        while current:
            transactions.append(current.data)
            current = current.next
        
        return transactions
    
    def get_recent_transactions(self, n=10):
        """
        Get the last N transactions (most recent ones)
        Goes backward from tail to head
        """
        transactions = []
        current = self.tail
        count = 0
        
        # Walk backward from tail
        while current and count < n:
            transactions.append(current.data)
            current = current.prev
            count += 1
        
        return transactions
    
    def get_size(self):
        """Get how many transactions we have"""
        return self.size
    
    def get_total_revenue(self):
        """
        Add up all the money from all transactions
        """
        total = 0.0
        current = self.head
        
        # Go through each transaction and add the money
        while current:
            total += current.data.amount_paid
            current = current.next
        
        return total
    
    def get_revenue_by_vehicle_type(self):
        """
        Calculate how much money came from each vehicle type
        Returns a dictionary like: {'car': 25.0, 'truck': 20.0}
        """
        revenue = {}
        current = self.head
        
        # Go through each transaction
        while current:
            vehicle_type = current.data.vehicle_type
            amount = current.data.amount_paid
            
            # Add to the total for this vehicle type
            if vehicle_type in revenue:
                revenue[vehicle_type] += amount
            else:
                revenue[vehicle_type] = amount
            
            current = current.next
        
        return revenue
