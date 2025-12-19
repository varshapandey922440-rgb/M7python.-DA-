class BusReservation:
    """
    Simulates a basic bus ticket reservation system.
    """

    MAX_SEATS = 40

    def __init__(self):
        self.routes = {
            "Mumbai to Pune": 500,
            "Delhi to Jaipur": 600,
            "Bangalore to Chennai": 700,
            "Hyderabad to Vijayawada": 450
        }
        self.tickets = {}
        self.route_seats = {route: [] for route in self.routes}
        self.next_ticket_id = 10001

    def _validate_mobile(self, mobile):
        return mobile.isdigit() and len(mobile) == 10

    def show_routes(self):
        print("\n--- Available Routes ---")
        for route, price in self.routes.items():
            print(f"{route} - ₹{price}")

    def book_ticket(self):
        name = input("Enter passenger name: ").strip()

        try:
            age = int(input("Enter passenger age: "))
        except ValueError:
            print("Age must be a number.")
            return

        mobile = input("Enter mobile number: ").strip()
        if not self._validate_mobile(mobile):
            print("Mobile number must be 10 digits.")
            return

        self.show_routes()
        route = input("Enter route exactly as shown: ").strip()

        if route not in self.routes:
            print("Invalid route selected.")
            return

        if len(self.route_seats[route]) >= self.MAX_SEATS:
            print("Sorry, bus is fully booked for this route.")
            return

        seat_number = len(self.route_seats[route]) + 1
        ticket_id = self.next_ticket_id

        self.tickets[ticket_id] = {
            "name": name,
            "age": age,
            "mobile": mobile,
            "route": route,
            "price": self.routes[route],
            "seat": seat_number
        }

        self.route_seats[route].append(seat_number)
        self.next_ticket_id += 1

        print("\n--- Ticket Booked Successfully ---")
        print(f"Ticket ID   : {ticket_id}")
        print(f"Passenger   : {name}")
        print(f"Route       : {route}")
        print(f"Seat Number : {seat_number}")
        print(f"Fare        : ₹{self.routes[route]}")

    def view_ticket(self):
        try:
            ticket_id = int(input("Enter ticket ID: "))
        except ValueError:
            print("Invalid ticket ID.")
            return

        ticket = self.tickets.get(ticket_id)
        if not ticket:
            print("Ticket not found.")
            return

        print("\n--- Ticket Details ---")
        print(f"Name  : {ticket['name']}")
        print(f"Age   : {ticket['age']}")
        print(f"Route : {ticket['route']}")
        print(f"Seat  : {ticket['seat']}")
        print(f"Fare  : ₹{ticket['price']}")

    def cancel_ticket(self):
        try:
            ticket_id = int(input("Enter ticket ID to cancel: "))
        except ValueError:
            print("Invalid ticket ID.")
            return

        ticket = self.tickets.get(ticket_id)
        if not ticket:
            print("Ticket not found.")
            return

        self.route_seats[ticket["route"]].remove(ticket["seat"])
        del self.tickets[ticket_id]

        print("Ticket cancelled successfully.")

    def run_system(self):
        while True:
            print("\n*** Bus Reservation System Menu ***")
            print("1. Show Available Routes")
            print("2. Book Ticket")
            print("3. View Ticket")
            print("4. Cancel Ticket")
            print("5. Exit")

            choice = input("Enter your choice (1–5): ").strip()

            if choice == "1":
                self.show_routes()
            elif choice == "2":
                self.book_ticket()
            elif choice == "3":
                self.view_ticket()
            elif choice == "4":
                self.cancel_ticket()
            elif choice == "5":
                print("Thank you for using Bus Reservation System.")
                break
            else:
                print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    bus = BusReservation()
    bus.run_system()