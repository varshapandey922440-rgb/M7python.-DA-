class ClinicAppointment:
    """
    Manages patient appointments for a clinic with features for booking,
    viewing, and cancelling appointments, and tracking doctor availability.
    """

    TIME_SLOT = ["10am", "11am", "12am", "2am", "3am", "4am", "5am"]
    DOCTOR = ["Dr.gupta", "Dr.shah", "Dr.dubey"]
    MAX_APPOINTMENTS_PER_SLOT = 3

    def __init__(self):
        self.appointments = {
            doctor: {slot: [] for slot in self.TIME_SLOT}
            for doctor in self.DOCTOR
        }

    def _get_patient_details(self):
        name = input("Enter patient name: ").strip()
        age = input("Enter patient age: ").strip()
        mobile = input("Enter patient mobile number: ").strip()
        return name, age, mobile

    def book_appointment(self):
        name, age, mobile = self._get_patient_details()

        print("\nAvailable Doctors:")
        for doc in self.DOCTOR:
            print(f"- {doc}")

        doctor = input("Enter preferred doctor name: ").strip()
        if doctor not in self.DOCTOR:
            print("Invalid doctor name. Please try again.")
            return

        print("\nAvailable Time Slots:")
        for slot in self.TIME_SLOT:
            count = len(self.appointments[doctor][slot])
            availability = "Available" if count < self.MAX_APPOINTMENTS_PER_SLOT else "Full"
            print(f"- {slot}: {availability} ({count}/{self.MAX_APPOINTMENTS_PER_SLOT} booked)")

        time_slot = input("Enter preferred time slot: ").strip()
        if time_slot not in self.TIME_SLOT:
            print("Invalid time slot. Please try again.")
            return

        if len(self.appointments[doctor][time_slot]) < self.MAX_APPOINTMENTS_PER_SLOT:
            patient_details = {
                "name": name,
                "age": age,
                "mobile": mobile,
                "doctor": doctor,
                "time": time_slot
            }
            self.appointments[doctor][time_slot].append(patient_details)
            print(f"\nAppointment confirmed for {name} with {doctor} at {time_slot}.")
        else:
            print(f"\nSorry, {doctor} is full at {time_slot}. Please select another slot.")

    def view_cancel_appointment(self, cancel=False):
        mobile = input("Enter your mobile number to view/cancel appointment: ").strip()
        found_appointments = []

        for doctor in self.DOCTOR:
            for slot in self.TIME_SLOT:
                for appointment in self.appointments[doctor][slot]:
                    if appointment["mobile"] == mobile:
                        found_appointments.append((doctor, slot, appointment))

        if not found_appointments:
            print("No appointment found for that mobile number")
            return

        print(f"\nFound {len(found_appointments)} appointments:")
        for i, (doctor, slot, appt) in enumerate(found_appointments, start=1):
            print(f"{i}. {appt['name']} with {doctor} at {slot}")

        if cancel:
            try:
                choice = int(input("Enter the number of appointment to cancel (or 0 to exit): "))

                if choice == 0:
                    return
                elif 1 <= choice <= len(found_appointments):
                    doc, slot, appt = found_appointments[choice - 1]
                    self.appointments[doc][slot].remove(appt)
                    print(f"Appointment {choice} successfully cancelled.")
                else:
                    print("Invalid choice")

            except ValueError:
                print("Invalid input. Please enter a number")

    def run_system(self):
        while True:
            print("\n*** Clinic Appointment System Menu ***")
            print("1. Book appointment")
            print("2. View/Cancel appointment")
            print("3. Exit")

            try:
                choice = int(input("Enter your choice (1-3): "))

                if choice == 1:
                    self.book_appointment()
                elif choice == 2:
                    self.view_cancel_appointment(cancel=True)
                elif choice == 3:
                    print("Exiting system. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter 1, 2, or 3")

            except ValueError:
                print("Invalid input. Please enter a number")


if __name__ == "__main__":
    clinic = ClinicAppointment()
    clinic.run_system()