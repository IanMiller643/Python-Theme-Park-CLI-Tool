ride_name = "Sky Loop"
max_capacity = 24
current_riders = 20
is_open = True


def calculate_utilization(riders, capacity):
    return riders / capacity


utilization = calculate_utilization(current_riders, max_capacity)


print(f"Ride: {ride_name}")
print(f"Open: {is_open}")
print(f"Capacity used: {current_riders}/{max_capacity}")
print(f"Utilization: {utilization:.2%}")

sky_loop_min_height = 48
adult_base_price = 60.00



def check_ride_eligibility(visitor_height, minimum_height):
    """
    Determine whether a visitor is tall enough to ride.

    Parameters:
        visitor_height: The visitor's height in inches.
        minimum_height: The ride's minimum height in inches
            (Sky Loop: 48 inches).

    Returns:
        True if eligible, False if too short,
        None if an input is missing or invalid.

    Eligibility rule:
        - visitor_height >= minimum_height -> True
          (exactly 48 inches on Sky Loop is eligible)
        - visitor_height < minimum_height -> False
        - either value is None, 0, or negative -> None
    """
    if visitor_height is None or minimum_height is None:
        return None
    if visitor_height <= 0 or minimum_height <= 0:
        return None
    if visitor_height >= minimum_height:
        return True
    return False



def calculate_ticket_price(ticket_type, base_price):
    """
    Determine a ticket price from its category.

    Parameters:
        ticket_type: "adult", "child", or "senior"
            (lowercase, exactly as written).
        base_price: The adult price in dollars
            (ParkPulse uses $60.00).

    Returns:
        The price as a number, or None for an
        unknown category or an invalid base price.

    Pricing rules:
        - "adult"  -> 100% of base_price  ($60.00)
        - "child"  -> 50% of base_price   ($30.00)
        - "senior" -> 75% of base_price   ($45.00)
        - any other ticket_type -> None
        - base_price is None, 0, or negative -> None
    """
    if base_price is None or base_price <= 0:
        return None

    if ticket_type == "adult":
        return base_price
    elif ticket_type == "child":
        return base_price * 0.5
    elif ticket_type == "senior":
        return base_price * 0.75
    else:
        return None



def check_capacity(current_riders, max_capacity):

    if max_capacity is None or max_capacity <= 0:
        return None
    if current_riders is None or current_riders < 0:
        return None
    if current_riders > max_capacity:
        return None

    if current_riders == max_capacity:
        return "full"
    if calculate_utilization(current_riders, max_capacity) >= 0.8:
        return "near capacity"
    return "available"





capacity_status = check_capacity(current_riders, max_capacity)
adult_price = calculate_ticket_price("adult", adult_base_price)
eligible_at_min = check_ride_eligibility(48, sky_loop_min_height)

print(f"Capacity status: {capacity_status}")
print(f"Adult ticket: ${adult_price:.2f}")
print(f"Eligible at 48 inches: {eligible_at_min}")



def get_menu_choice():
    """
    Ask the user to pick a menu option.

    Prompt (exactly): "Choose an option (1-5): "

    Returns:
        The choice as a string, "1" through "5",
        or None if the choice is invalid.

    Rules:
        - Remove surrounding spaces with .strip()
          (" 3 " counts as "3").
        - Valid choices are exactly "1", "2", "3",
          "4", or "5".
        - Anything else ("", "6", "3.0", "exit"):
          print "Please enter a number from 1 to 5."
          and return None.

    TODO:
        1. Read input with the prompt above.
        2. Remove surrounding whitespace.
        3. Check whether the choice is valid.
        4. Return the choice, or print the message
           and return None.
    """
    choices = set('12345')

    choice = input('Choose an option (1-5): ').strip() 

    if len(choice) > 1 or choice not in choices:
        return None
    else:
        return choice




def get_yes_no(prompt):
    choice = input(prompt).strip().lower()

    if choice == 'yes' or choice == 'y':
        return True
    elif choice == 'no' or choice == 'n':
	    return False
    else:
        print('Choose an option (1-5): ')
        return 



def get_numeric_input(prompt):
    for i in range(3):
        num = input(prompt).strip()

        if num.isdigit() and int(num) >= 0:
            return int(num)
        else:
            print('Please enter a whole number (0 or more).')

    print('Too many invalid entries.')
    return None


        

def run_menu():
    """
    Run the ParkPulse menu until the user exits.

    Each time through the loop, print an empty line
    and this menu (exactly), then call get_menu_choice():

        ParkPulse — Sky Loop
        1. Show attraction summary
        2. Check ride eligibility
        3. Price a ticket
        4. Simulate the queue
        5. Exit

    What each choice does:
        "1" -> call display_attraction_summary()
        "2" -> height = get_numeric_input(
                   "Visitor height in inches: ")
               If height is None, go back to the menu.
               Otherwise call check_ride_eligibility(height, 48):
                 True  -> "Eligible to ride Sky Loop."
                 False -> "Not tall enough: Sky Loop requires 48 inches."
                 None  -> "Height must be more than 0 inches."
        "3" -> ticket_type = input(
                   "Ticket type (adult/child/senior): ")
               cleaned with .strip().lower(), then
               calculate_ticket_price(ticket_type, 60.00):
                 a price -> f"{ticket_type} ticket: ${price:.2f}"
                            (for example "child ticket: $30.00")
                 None    -> "Unknown ticket type. Choose adult, child, or senior."
        "4" -> call simulate_queue()
        "5" -> get_yes_no("Exit ParkPulse? [Y/N]: "):
                 True        -> print "Goodbye!" and end the loop
                 False/None  -> go back to the menu
        None (invalid choice) -> go back to the menu
               (get_menu_choice() already printed the message)

    TODO:
        1. Choose the loop: it must repeat until
           the user confirms Exit.
        2. Print the menu and get the choice.
        3. Use continue for an invalid choice.
        4. Handle each choice with if/elif.
        5. Use break when the user confirms Exit.
    """
    loop = True
    
    while loop:
        choice = get_menu_choice()

	
run_menu()

# ---------------------------------------------------
# FEATURE 7: QUEUE SIMULATION
# ---------------------------------------------------

def simulate_queue():
    """
    Simulate Sky Loop ride cycles until the line is empty.

    Queue rules:
        - Ask: get_numeric_input("Guests in line: ")
          If it returns None, return without simulating.
        - If 0 guests are waiting, print
          "No one is waiting." and return.
        - Each ride cycle boards up to the Sky Loop
          max capacity (24 riders: use your Week 1
          variable, not the number 24).
          If fewer are waiting, all of them board.
        - Each ride cycle takes 5 minutes.
        - After each cycle, get the status with
          check_capacity(boarding, <your max capacity variable>)
          and print (exactly):
          f"Cycle {cycle}: {boarding} board ({status}), {waiting} still waiting"
        - Stop when 0 guests are waiting, then print:
          f"Line cleared. Ride cycles: {cycles}. Total time: {minutes} minutes."

    Example (50 guests in line):
        Cycle 1: 24 board (full), 26 still waiting
        Cycle 2: 24 board (full), 2 still waiting
        Cycle 3: 2 board (available), 0 still waiting
        Line cleared. Ride cycles: 3. Total time: 15 minutes.

    TODO:
        1. Track the state: guests waiting, cycle count.
        2. Choose the loop and its stopping condition.
        3. Each cycle: work out how many board, update
           the guests waiting, and count the cycle.
        4. Reuse check_capacity() for the status.
        5. Print each cycle, then the final line.

    Think:
        Which value gets smaller on every pass?
        What prevents an infinite loop?
    """
    guests = get_numeric_input("Guests in line: ")
    cycles = 0

    if guests == None:
        return None
    if guests == 0:
        print("No one is waiting. ")
        return 

    while guests > 0:
        if guests >= max_capacity:
            boarding = max_capacity
        else:
            boarding = guests
        
        cycles += 1
        guests = guests - boarding
        status = check_capacity(boarding, max_capacity)
        print(f"Cycle {cycles}: {boarding} board ({status}), {guests} still waiting")

    print(f"Line cleared. Ride cycles: {cycles}. Total time: {cycles*5} minutes.")



# ---------------------------------------------------
# FEATURE 8: ATTRACTION SUMMARY
# ---------------------------------------------------

def display_attraction_summary():
    """
    Print a readable summary of Sky Loop.

    Use your Week 1 variables (name, max capacity,
    current riders, open) and your Week 2 functions.
    Do not hard-code the numbers in the output.

    Print exactly these lines for the Week 1 data:

        Sky Loop summary
          Open: yes
          Riders: 20 of 24
          Utilization: 83.33%
          Capacity: near capacity
          Tickets: adult $60.00, child $30.00, senior $45.00

    Formatting rules:
        - Open: "yes" if the attraction is open, else "no".
        - Utilization: current riders / max capacity,
          shown with :.2% (Week 1).
        - Capacity: the string check_capacity() returns.
        - Prices: from calculate_ticket_price(..., 60.00),
          shown with :.2f (two decimal places).

    TODO:
        1. Reuse the Week 1 variables.
        2. Call your Week 2 functions for the
           capacity status and prices.
        3. Format the numbers with f-strings.
        4. Print the lines above.
    """
    print('Sky Loop Summary')
    print(f'  Open: {is_open}')
    print(f'  Riders: {current_riders} of {max_capacity}')
    print(f'  Utilization: {utilization:.2%}')
    print(f'  Capacity: {check_capacity(current_riders, max_capacity)}')
    print(  'Tickets: adult $60.00, child $30.00, senior $45.00')
    



# ---------------------------------------------------
# FEATURE 9: APPLICATION INTEGRATION
# ---------------------------------------------------

# TODO:
# Start the menu: call run_menu() once, as the
# last line of this file (below all the functions).
#
# Your Week 1 status message and any Week 2 test
# prints will still show first. Then the menu starts.
# Choosing 5 and answering Y ends the program.


