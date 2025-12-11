class SelectionSort:
    """Selection Sort for transactions"""
    
    @staticmethod
    def sort_by_amount(transactions, ascending=True):
        """
        Sort transactions by money amount
        
        How it works:
        1. Look at all transactions
        2. Find the smallest (or biggest) one
        3. Put it in the front
        4. Repeat with the rest
        
        Args:
            transactions: List of transactions
            ascending: True = smallest first, False = biggest first
        """
        # Make a copy
        sorted_list = transactions.copy()
        n = len(sorted_list)
        
        # Go through each position in the list
        for i in range(n):
            # Start by assuming the current position has the right item
            best_position = i
            
            # Look through the rest of the list
            for j in range(i + 1, n):
                # If ascending, find the smallest
                if ascending:
                    if sorted_list[j].amount_paid < sorted_list[best_position].amount_paid:
                        best_position = j
                # If not, find the biggest
                else:
                    if sorted_list[j].amount_paid > sorted_list[best_position].amount_paid:
                        best_position = j
            
            # Cool trick! This is Python's special way to swap two items in one line
            # It does this: temp = sorted_list[i]
            #               sorted_list[i] = sorted_list[best_position]
            #               sorted_list[best_position] = temp
            # But all at once! Left side gets values from right side at same time
            sorted_list[i], sorted_list[best_position] = sorted_list[best_position], sorted_list[i]
        
        return sorted_list
