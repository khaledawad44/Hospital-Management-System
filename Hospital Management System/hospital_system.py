from datetime import datetime

class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        if not isinstance(patient_id, int):
            raise ValueError("Patient ID must be an integer.")
        if age <= 0:
            raise ValueError("Age must be positive.")

        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease
        self.visit_history = []

    def update_details(self, name=None, age=None, gender=None, disease=None):
        if name:
            self.name = name
        if age:
            if age <= 0:
                raise ValueError("Age must be positive.")
            self.age = age
        if gender:
            self.gender = gender
        if disease:
            self.disease = disease

    def __str__(self):
        return f"ID: {self.patient_id}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Disease: {self.disease}"

class Doctor:
    def __init__(self, doctor_id, name, age, gender, specialty):
        if not isinstance(doctor_id, int):
            raise ValueError("Doctor ID must be an integer.")
        if age <= 0:
            raise ValueError("Age must be positive.")

        self.doctor_id = doctor_id
        self.name = name
        self.age = age
        self.gender = gender
        self.specialty = specialty
        self.availability = True  # True means available

    def set_availability(self, status):
        if not isinstance(status, bool):
            raise ValueError("Availability must be True or False.")
        self.availability = status

    def __str__(self):
        return f"ID: {self.doctor_id}, Name: {self.name}, Specialty: {self.specialty}, Available: {self.availability}"

class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, appointment_date):
        if not isinstance(appointment_id, int):
            raise ValueError("Appointment ID must be an integer.")

        # Validate date format
        try:
            self.appointment_date = datetime.strptime(appointment_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in format YYYY-MM-DD.")

        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id

    def __str__(self):
        return f"Appointment ID: {self.appointment_id}, Patient ID: {self.patient_id}, Doctor ID: {self.doctor_id}, Date: {self.appointment_date.date()}"

class HospitalSystem:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.appointments = {}

        self.load_data()

    # -------------------- PATIENT METHODS --------------------

    def add_patient(self):
        try:
            patient_id = int(input("Enter Patient ID: "))
            if patient_id in self.patients:
                raise ValueError("Patient ID already exists.")

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            disease = input("Enter Disease: ")

            patient = Patient(patient_id, name, age, gender, disease)
            self.patients[patient_id] = patient
            print("Patient added successfully.")

        except Exception as e:
            print("Error:", e)

    # -------------------- DOCTOR METHODS --------------------

    def add_doctor(self):
        try:
            doctor_id = int(input("Enter Doctor ID: "))
            if doctor_id in self.doctors:
                raise ValueError("Doctor ID already exists.")

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            specialty = input("Enter Specialty: ")

            doctor = Doctor(doctor_id, name, age, gender, specialty)
            self.doctors[doctor_id] = doctor
            print("Doctor added successfully.")

        except Exception as e:
            print("Error:", e)

    # -------------------- APPOINTMENT METHODS --------------------

    def add_appointment(self):
        try:
            appointment_id = int(input("Enter Appointment ID: "))
            if appointment_id in self.appointments:
                raise ValueError("Appointment ID already exists.")

            patient_id = int(input("Enter Patient ID: "))
            doctor_id = int(input("Enter Doctor ID: "))
            date = input("Enter Date (YYYY-MM-DD): ")

            if patient_id not in self.patients:
                raise ValueError("Patient does not exist.")
            if doctor_id not in self.doctors:
                raise ValueError("Doctor does not exist.")
            if not self.doctors[doctor_id].availability:
                raise ValueError("Doctor is not available.")

            appointment = Appointment(appointment_id, patient_id, doctor_id, date)

            self.appointments[appointment_id] = appointment
            self.doctors[doctor_id].set_availability(False)

            print("Appointment created successfully.")

        except Exception as e:
            print("Error:", e)

    # -------------------- VIEW METHODS --------------------

    def view_patients(self):
        for patient in self.patients.values():
            print(patient)

    def view_doctors(self):
        for doctor in self.doctors.values():
            print(doctor)

    def view_appointments(self):
        for appointment in self.appointments.values():
            print(appointment)

    # -------------------- FILE HANDLING --------------------

    def save_data(self):
        try:
            with open("patients.txt", "w") as f:
                for p in self.patients.values():
                    f.write(f"{p.patient_id},{p.name},{p.age},{p.gender},{p.disease}\n")

            with open("doctors.txt", "w") as f:
                for d in self.doctors.values():
                    f.write(f"{d.doctor_id},{d.name},{d.age},{d.gender},{d.specialty},{d.availability}\n")

            with open("appointments.txt", "w") as f:
                for a in self.appointments.values():
                    f.write(f"{a.appointment_id},{a.patient_id},{a.doctor_id},{a.appointment_date.date()}\n")

        except Exception as e:
            print("File saving error:", e)

    def load_data(self):
        try:
            with open("patients.txt", "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) == 5:
                        p = Patient(int(data[0]), data[1], int(data[2]), data[3], data[4])
                        self.patients[p.patient_id] = p
        except:
            pass

        try:
            with open("doctors.txt", "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) == 6:
                        d = Doctor(int(data[0]), data[1], int(data[2]), data[3], data[4])
                        d.set_availability(data[5] == "True")
                        self.doctors[d.doctor_id] = d
        except:
            pass

        try:
            with open("appointments.txt", "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) == 4:
                        a = Appointment(int(data[0]), int(data[1]), int(data[2]), data[3])
                        self.appointments[a.appointment_id] = a
        except:
            pass

    # -------------------- MENU --------------------

    def menu(self):
        while True:
            print("\n--- Hospital Management System ---")
            print("1. Add Patient")
            print("2. Add Doctor")
            print("3. Create Appointment")
            print("4. View Patients")
            print("5. View Doctors")
            print("6. View Appointments")
            print("7. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.add_doctor()
            elif choice == "3":
                self.add_appointment()
            elif choice == "4":
                self.view_patients()
            elif choice == "5":
                self.view_doctors()
            elif choice == "6":
                self.view_appointments()
            elif choice == "7":
                self.save_data()
                print("Data saved. Exiting system.")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    system = HospitalSystem()
    system.menu()
