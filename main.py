import tkinter as tk
from tkinter import messagebox
from toll_booth_system import TollBoothSystem

# Create the driver
system = TollBoothSystem("My Toll Booth")

# Create main window
window = tk.Tk()
window.title("Toll Booth System")
window.geometry("900x600")

# Title at top
title = tk.Label(window, text="TOLL BOOTH SYSTEM", font=("Arial", 20, "bold"))
title.pack(pady=10)

# Main container
main_frame = tk.Frame(window)
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

# Left side - Buttons
button_frame = tk.Frame(main_frame, width=300)
button_frame.pack(side="left", fill="y", padx=(0, 10))

# Right side - Display area
display_frame = tk.Frame(main_frame)
display_frame.pack(side="right", fill="both", expand=True)

# Display text box
display_box = tk.Text(display_frame, font=("Courier", 10), width=50, height=30)
display_box.pack(fill="both", expand=True)

# --- BUTTON FUNCTIONS ---

def add_car():
    """Add a car to queue"""
    plate = plate_entry.get().strip().upper()
    if not plate:
        messagebox.showwarning("Error", "Please enter a license plate!")
        return
    
    system.add_vehicle_to_queue("car", plate)
    plate_entry.delete(0, tk.END)
    show_queue()
    messagebox.showinfo("Success", f"Car {plate} added to queue!")

def add_motorcycle():
    """Add a motorcycle to queue"""
    plate = plate_entry.get().strip().upper()
    if not plate:
        messagebox.showwarning("Error", "Please enter a license plate!")
        return
    
    system.add_vehicle_to_queue("motorcycle", plate)
    plate_entry.delete(0, tk.END)
    show_queue()
    messagebox.showinfo("Success", f"Motorcycle {plate} added to queue!")

def add_truck():
    """Add a truck to queue"""
    plate = plate_entry.get().strip().upper()
    if not plate:
        messagebox.showwarning("Error", "Please enter a license plate!")
        return
    
    system.add_vehicle_to_queue("truck", plate)
    plate_entry.delete(0, tk.END)
    show_queue()
    messagebox.showinfo("Success", f"Truck {plate} added to queue!")

def add_bus():
    """Add a bus to queue"""
    plate = plate_entry.get().strip().upper()
    if not plate:
        messagebox.showwarning("Error", "Please enter a license plate!")
        return
    
    system.add_vehicle_to_queue("bus", plate)
    plate_entry.delete(0, tk.END)
    show_queue()
    messagebox.showinfo("Success", f"Bus {plate} added to queue!")

def process_next():
    """Process next vehicle"""
    if system.vehicle_queue.is_empty():
        messagebox.showwarning("Empty", "No vehicles in queue!")
        return
    
    vehicle = system.vehicle_queue.peek()
    system.process_next_vehicle()
    show_queue()
    messagebox.showinfo("Processed", f"Processed: {vehicle.license_plate}")

def show_queue():
    """Show current queue"""
    display_box.delete(1.0, tk.END)
    
    text = "=== VEHICLES IN QUEUE ===\n\n"
    
    if system.vehicle_queue.is_empty():
        text += "No vehicles waiting\n"
    else:
        current = system.vehicle_queue.front
        position = 1
        while current:
            vehicle = current.data
            text += f"{position}. {vehicle.license_plate} - {vehicle.vehicle_type} - ${vehicle.get_toll_amount():.2f}\n"
            current = current.next
            position += 1
    
    text += f"\nTotal vehicles: {system.vehicle_queue.get_size()}"
    display_box.insert(1.0, text)

def show_transactions():
    """Show transaction history"""
    display_box.delete(1.0, tk.END)
    
    text = "=== TRANSACTION HISTORY ===\n\n"
    
    transactions = system.transaction_list.get_recent_transactions(20)
    
    if not transactions:
        text += "No transactions yet\n"
    else:
        for trans in transactions:
            time = trans.timestamp.strftime("%H:%M:%S")
            text += f"#{trans.transaction_id} - {trans.license_plate} - "
            text += f"{trans.vehicle_type} - ${trans.amount_paid:.2f} - {time}\n"
    
    text += f"\nTotal transactions: {system.transaction_list.get_size()}"
    display_box.insert(1.0, text)

def generate_report():
    """Generate a complete report"""
    display_box.delete(1.0, tk.END)
    
    from selection_sort import SelectionSort
    
    text = "=" * 50 + "\n"
    text += "           TOLL BOOTH REPORT\n"
    text += "=" * 50 + "\n\n"
    
    # Summary
    total = system.transaction_list.get_total_revenue()
    count = system.transaction_list.get_size()
    queue_count = system.vehicle_queue.get_size()
    
    text += "SUMMARY:\n"
    text += f"  Total Money: ${total:.2f}\n"
    text += f"  Vehicles Processed: {count}\n"
    text += f"  Vehicles Waiting: {queue_count}\n"
    
    if count > 0:
        average = total / count
        text += f"  Average per Vehicle: ${average:.2f}\n"
    
    # Money by type
    text += "\n" + "-" * 50 + "\n"
    text += "MONEY BY VEHICLE TYPE:\n"
    text += "-" * 50 + "\n"
    
    revenue_by_type = system.transaction_list.get_revenue_by_vehicle_type()
    
    for vehicle_type in ["car", "motorcycle", "truck", "bus"]:
        if vehicle_type in revenue_by_type:
            amount = revenue_by_type[vehicle_type]
            percent = (amount / total * 100) if total > 0 else 0
            text += f"  {vehicle_type.upper():12s}: ${amount:8.2f}  ({percent:.1f}%)\n"
    
    # Top transactions
    transactions = system.transaction_list.get_all_transactions()
    
    if transactions:
        text += "\n" + "-" * 50 + "\n"
        text += "TOP 5 HIGHEST PAYMENTS:\n"
        text += "-" * 50 + "\n"
        
        sorted_trans = SelectionSort.sort_by_amount(transactions, ascending=False)
        
        for i, trans in enumerate(sorted_trans[:5], 1):
            text += f"  {i}. {trans.license_plate} - ${trans.amount_paid:.2f} ({trans.vehicle_type})\n"
    
    text += "\n" + "=" * 50 + "\n"
    text += "           END OF REPORT\n"
    text += "=" * 50
    
    display_box.insert(1.0, text)
    messagebox.showinfo("Report", "Report generated successfully!")

def add_demo():
    """Add demo vehicles"""
    demo = [
        ("car", "ABC123"),
        ("truck", "XYZ789"),
        ("motorcycle", "MC001"),
        ("bus", "BUS555"),
        ("car", "DEF456")
    ]
    
    for vtype, plate in demo:
        system.add_vehicle_to_queue(vtype, plate)
    
    show_queue()
    messagebox.showinfo("Demo", "Added 5 demo vehicles!")

def clear_all():
    """Clear everything"""
    result = messagebox.askyesno("Clear", "Delete everything?")
    if result:
        global system
        system = TollBoothSystem("My Toll Booth")
        display_box.delete(1.0, tk.END)
        display_box.insert(1.0, "All data cleared!")

# --- CREATE BUTTONS ---

# License plate input
tk.Label(button_frame, text="License Plate:", font=("Arial", 12)).pack(pady=(10, 5))
plate_entry = tk.Entry(button_frame, font=("Arial", 12), width=20)
plate_entry.pack(pady=(0, 20))

# Add vehicle buttons
tk.Label(button_frame, text="Add Vehicle:", font=("Arial", 11, "bold")).pack()

btn_car = tk.Button(button_frame, text="Add CAR ($5)", command=add_car, 
                     width=20, height=2, font=("Arial", 10))
btn_car.pack(pady=5)

btn_moto = tk.Button(button_frame, text="Add MOTORCYCLE ($3)", command=add_motorcycle,
                      width=20, height=2, font=("Arial", 10))
btn_moto.pack(pady=5)

btn_truck = tk.Button(button_frame, text="Add TRUCK ($10)", command=add_truck,
                       width=20, height=2, font=("Arial", 10))
btn_truck.pack(pady=5)

btn_bus = tk.Button(button_frame, text="Add BUS ($8)", command=add_bus,
                     width=20, height=2, font=("Arial", 10))
btn_bus.pack(pady=5)

# Separator
tk.Label(button_frame, text="").pack(pady=5)

# Process button
btn_process = tk.Button(button_frame, text="PROCESS NEXT", command=process_next,
                         width=20, height=2, font=("Arial", 11, "bold"), bg="lightgreen")
btn_process.pack(pady=5)

# Separator
tk.Label(button_frame, text="").pack(pady=5)
tk.Label(button_frame, text="View:", font=("Arial", 11, "bold")).pack()

# View buttons
btn_queue = tk.Button(button_frame, text="Show Queue", command=show_queue,
                       width=20, height=2, font=("Arial", 10))
btn_queue.pack(pady=5)

btn_trans = tk.Button(button_frame, text="Show Transactions", command=show_transactions,
                       width=20, height=2, font=("Arial", 10))
btn_trans.pack(pady=5)

btn_report = tk.Button(button_frame, text="Generate Report", command=generate_report,
                        width=20, height=2, font=("Arial", 10, "bold"), bg="lightblue")
btn_report.pack(pady=5)

# Separator
tk.Label(button_frame, text="").pack(pady=5)

# Other buttons
btn_demo = tk.Button(button_frame, text="Add Demo Data", command=add_demo,
                      width=20, height=2, font=("Arial", 10), bg="lightyellow")
btn_demo.pack(pady=5)

btn_clear = tk.Button(button_frame, text="Clear All", command=clear_all,
                       width=20, height=2, font=("Arial", 10), bg="lightcoral")
btn_clear.pack(pady=5)

# Show queue at start
show_queue()

# Run the program
window.mainloop()
