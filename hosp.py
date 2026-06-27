class Doctor:
    def __init__(self, name, specialization, experience):
        self.name = name
        self.specialization = specialization
        self.experience = experience

    def __str__(self):
        return (
            f"Dr. {self.name}\n"
            f"Specialization: {self.specialization}\n"
            f"Experience: {self.experience} years"
        )


class Patient:
    def __init__(self, name, age, disease, bill, doctor):
        self.name = name
        self.age = age
        self.disease = disease
        self.__bill = bill if bill > 0 else 0
        self.doctor = doctor

    @property
    def bill(self):
        return self.__bill

    @bill.setter
    def bill(self, amount):
        if amount >= 0:
            self.__bill = amount
        else:
            print("Invalid amount.")
            self.__bill = 0

    def __str__(self):
        return (
            f"Patient: {self.name}\n"
            f"Age: {self.age}\n"
            f"Disease: {self.disease}\n"
            f"Doctor: Dr. {self.doctor.name} ({self.doctor.specialization})\n"
            f"Bill: {self.bill}"
        )


class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def admit_patient(self, patient):
        self.patients.append(patient)

    def display_doctors(self):
        if not self.doctors:
            print("No doctors available.")
            return

        for doctor in self.doctors:
            print(doctor)
            print("-" * 30)

    def display_patients(self):
        if not self.patients:
            print("No patients admitted.")
            return

        for patient in self.patients:
            print(patient)
            print("-" * 30)

    def search_patient(self, name):
        for patient in self.patients:
            if patient.name.lower() == name.lower():
                print(patient)
                return
        print("Patient not found.")

    def discharge_patient(self, name):
        for patient in self.patients:
            if patient.name.lower() == name.lower():
                self.patients.remove(patient)
                print(f"{patient.name} discharged successfully.")
                return
        print("Patient not found.")

    def update_bill(self, name, new_bill):
        for patient in self.patients:
            if patient.name.lower() == name.lower():
                patient.bill = new_bill
                print("Bill updated successfully.")
                return
        print("Patient not found.")

    def count_patients(self):
        print(f"Total Patients: {len(self.patients)}")

    def menu(self):
        while True:
            print("\n" + "=" * 40)
            print("     HOSPITAL MANAGEMENT SYSTEM")
            print("=" * 40)
            print("1. Add Doctor")
            print("2. Admit Patient")
            print("3. Discharge Patient")
            print("4. Search Patient")
            print("5. Display All Patients")
            print("6. Display All Doctors")
            print("7. Update Patient Bill")
            print("8. Count Total Patients")
            print("9. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if choice == 1:
                name = input("Doctor Name: ")
                specialization = input("Specialization: ")
                experience = int(input("Experience (years): "))

                doctor = Doctor(name, specialization, experience)
                self.add_doctor(doctor)
                print("Doctor added successfully.")

            elif choice == 2:
                if not self.doctors:
                    print("Please add a doctor first.")
                    continue

                name = input("Patient Name: ")
                age = int(input("Age: "))
                disease = input("Disease: ")
                bill = float(input("Bill Amount: "))

                print("\nAvailable Doctors")
                for i, doctor in enumerate(self.doctors):
                    print(f"{i}. Dr. {doctor.name} ({doctor.specialization})")

                try:
                    doc_choice = int(input("Select Doctor Number: "))
                    selected_doctor = self.doctors[doc_choice]
                except (ValueError, IndexError):
                    print("Invalid doctor selection.")
                    continue

                patient = Patient(name, age, disease, bill, selected_doctor)
                self.admit_patient(patient)
                print("Patient admitted successfully.")

            elif choice == 3:
                name = input("Enter patient name to discharge: ")
                self.discharge_patient(name)

            elif choice == 4:
                name = input("Enter patient name to search: ")
                self.search_patient(name)

            elif choice == 5:
                self.display_patients()

            elif choice == 6:
                self.display_doctors()

            elif choice == 7:
                name = input("Enter patient name: ")
                amount = float(input("Enter new bill amount: "))
                self.update_bill(name, amount)

            elif choice == 8:
                self.count_patients()

            elif choice == 9:
                print("Thank you for using Hospital Management System!")
                break

            else:
                print("Invalid choice. Try again.")


# ---------------- MAIN ----------------

hospital = Hospital()
hospital.menu()