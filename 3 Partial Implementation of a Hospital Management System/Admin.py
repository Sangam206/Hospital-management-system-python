
from Doctor import Doctor
from Patient import Patient

class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__address =  address

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self, username=None, password=None):
        """
        A method that deals with the login. Supports both CLI and GUI interaction.
        """
        if username is None and password is None:
            print("-----Login-----")
            username = input('Enter the username: ')
            password = input('Enter the password: ')

        if username == self.__username and password == self.__password:
            if username is not None:
                print("login successful")
            return True
        else:
            if username is not None:
                print("incorrect")
            return False


    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return True

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        first_name=input("enter the first name:")
        surname=input("enter surname:")
        speciality=input("enter specieality:")
        return first_name ,surname ,speciality
    """
        Get the details needed to add a doctor
        Returns:
            first name, surname and ...
          ... the speciality of the doctor in that order.
    """
        

    def doctor_management(self, doctors):

        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register Doctor')
        print(' 2 - Viewv Doctor')
        print(' 3 - Update Doctor')
        print(' 4 - Delete Doctor')

        #ToDo3
        op=input("input operation:")


        # register
        if op == '1':
            print("-----Register-----")
            
            # get the doctor details
            print('Enter the doctor\'s details:')
            first_name,surname,speciality=self.get_doctor_details()
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor. get_surname():
                    print("Name already exist")
                    return
            new_doctor=Doctor(first_name,surname,speciality)
            doctors.append(new_doctor)
            print("Doctor registered successfully")

        # View
        elif op == '2':
            print("-----List of Doctors-----")
            self.view(doctors)
            #ToDo7
            

        # Update
        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    doctor_index=self.find_index(index,doctors)
                    # menu
                    doctor=doctors[index]
                    if doctor_index!=False:
                        print("Choose the field to be updated:")
                        print(' 1 First name')
                        print(' 2 Surname')
                        print(' 3 Speciality')
                        op=int(input('input: '))
                        if op==1:
                            new_first_name=input("enter first name:")
                            doctor.set_first_name(new_first_name)
                            print("first name has been updated successfully")
                        elif op==2:
                            new_surname=input("enter surname:")
                            doctor.set_surname(new_surname)
                            print("surname has been updated successfully")
                        elif op==3:
                            new_speciality=input("enter specieality:")
                            doctor.set_speciality(new_speciality)
                            print("speciality has been updated successfully")
                        else:
                            print("--Invalid choice--")    
                                
                
                        break
                        
                    else:
                        print("Doctor not found")

                    
                        # doctor_index is the ID mines one (-1)
                        

                except ValueError: # the entered id could not be changed into an int
                    print('The ID entered is incorrect')

            

        # Delete
        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

            index = int(input('Enter the ID of the doctor to be deleted: ')) - 1  # -1 to adjust to zero-based index

            if self.find_index(index, doctors):  # Now passing the correct `index`
                del doctors[index]
                print("Doctor deleted")
            else:  
                print('The id entered is incorrect')

    
    def add_patient(self,patients):
        first_name=input("Enter first name to add: ")
        surname= input("Enter surname to add: ")
        age = input("Enter age to add: ")
        mobile=input("Enter mobile no to add: ")
        Postcode=input("Enter postcode to add: ")
        symptom=input("Enter symptom to add: ")
        # new_patient=Patient(first_name,surname,age,mobile,Postcode,symptom)
        # patients.append(new_patient)
        # print("patient added successfully")
         # Create new patient instance and add to the list
        new_patient = Patient(first_name, surname, age, mobile, Postcode, symptom)
        patients.append(new_patient)
        print("Patient added successfully")
        
        # Write updated patients list to file
        # self.save_patients_to_file("patients_file.txt", patients)

    def update_patient(self,patients):
         while True:
                print("-----Update patient`s Details-----")
                print( 'ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | symptoms')
                self.view(patients)
                try:
                    index = int(input('Enter the ID of the patients: ')) - 1
                    patient_index=self.find_index(index,patients)
                    # menu
                    patient=patients[index]
                    if patient_index!=False:
                        print("Choose the field to be updated:")
                        print(' 1 First name')
                        print(' 2 Surname')
                        print(' 3 age')
                        print(' 3 mobile no')
                        print(' 3 postcode')
                        print(' 3 symptoms')
                        op=int(input('input: '))
                        if op==1:
                            first_name=input("enter first name:")
                            patient.set_first_name(first_name)
                        elif op==2:
                            surname=input("enter surname:")
                            patient.set_surname(surname)
                        elif op==3:
                            age=input("enter age:")
                            patient.set_age(age)
                        elif op==4:
                            mobile=input("enter mobile no:")  
                            patient.set_mobile(mobile)
                        elif op==5:
                            postcode=input("enter postcode:")
                            patient.set_postcode(postcode)


                        elif op==6:
                            symptoms=input("enter symptoms:")
                            patient.set_symptoms(symptoms)

                        else:
                            print("--Invalid choice--")    
                                
                
                        break
                        
                    else:
                        print("Doctor not found")

                    
                        # doctor_index is the ID mines one (-1)
                        

                except ValueError: # the entered id could not be changed into an int
                    print('The ID entered is incorrect')

        
    # def save_patients_to_file(self, file_name, patients):
    #     """Save all patients to the text file."""
    #     with open(file_name, "w") as file:
    #         file.write("ID | Full Name | Doctor's Full Name | Age | Mobile | Postcode | Symptoms\n")
    #         file.write("-" * 80 + "\n")
    #         for patient in patients:
    #             line = f"{patient.full_name()} | {patient.get_doctor()} | {patient.get_age()} | {patient.get_mobile()} | {patient.get_postcode()} | {patient.get_symptoms()}"
    #             file.write(line + "\n")
    
    def view_patients(self, patients):
        print( 'ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | symptoms')

        self.view(patients)

    def view_assign_doctor(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        #ToDo10
        self.view(patients)
       

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')
            return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms() # print the patient symptoms

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctors)!=False:
                patients[patient_index].link(doctors[doctor_index].full_name()) # print the
                    
                # link the patients to the doctor and vice versa
                #ToDo11
                pass
                
                print('The patient is now assign to the doctor.')

            # if the id is not in the list of doctors
            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')


    def discharge(self, patients, discharge_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
       
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |symptoms |')
        self.view(patients)
        
        
        print("-----Discharge Patient-----")
        while True:
         op = input('Do you want to discharge a patient(Y/N):').lower()
         if op == 'yes' or op == 'y':
           
            dis_patient = int(input("enter a patients you want to discharge:"))-1
            removed_patient = patients.pop(dis_patient)
          
            discharge_patients.append(removed_patient)
            print("patient has been discharged")
            break
         elif op =='no' or 'n':
            print("you exicted")

        #ToDo12
        else:
             print('Invalid choice')

    def view_discharge(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode | symptoms')
        #ToDo13
        self.view(discharged_patients)

    def group_family(self,patients):
        """
        Group patients by their surname (family) and display them.
        Args:
            patients (list<Patient>): List of all active patients.
        """
        last_names = []
        for patient in patients:
            surname = patient.get_surname()  # Use the getter method
            if surname not in last_names:
                last_names.append(surname)
        
        for last_name in last_names:
            print(f"Family: {last_name}")
            print("ID |         Name         |  Age  |    Phone    |  Postcode  ")
            i = 1
            for patient in patients:
                if patient.get_surname() == last_name:  # Use the getter method
                    print(
                        f"{i:<3}| {patient.full_name():<20} | {patient.get_age():<5} | {patient.get_mobile():<10} | {patient.get_postcode()}"
                    )
                    i += 1
            
    def relocate_doctor(self, patients, doctors):
        """
        Allow the admin to reassign a doctor to a patient.
        Args:
            patients (list<Patient>): List of all active patients.
            doctors (list<Doctor>): List of all doctors.
        """
        print("-----Relocate Doctor-----")
        
        # Display the list of patients
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |')
        self.view(patients)
        
        # Get the patient index
        try:
            patient_index = int(input("Enter patient ID: ")) - 1
            if patient_index not in range(len(patients)):
                print("Invalid patient ID.")
                return
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return

        # Display the list of doctors
        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        
        # Get the doctor index
        try:
            doctor_index = int(input("Enter doctor ID: ")) - 1
            if doctor_index not in range(len(doctors)):
                print("Invalid doctor ID.")
                return
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return

        # Assign the new doctor to the patient
        patients[patient_index].link(doctors[doctor_index].full_name())
        print(f"Successfully relocate {patients[patient_index].full_name()} to {doctors[doctor_index].full_name()} ")        

    def symptom(self,patient):
        """
        Allows the user to input symptoms for a patient
        """
        print("1-add\n2-view")
        op=input("enter :")
        if op=='1':
         print('Enter the symptoms for the patient:')
         symptoms = input('Symptoms: ')
         patient.append(symptoms)
        #ToDo17
        elif op=='2': 
            self.view(symptoms)
    def appointments(self,doctors):
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index=int(input("Enter doctor for appointment: "))-1
        appointment=input("Enter appointment month : ")
        appointme = input("Enter appointment date: ")
        appp=appointment+"---"+appointme
        doctors[doctor_index].appointment(appp)

    def generate_report(self, doctors, patients, discharged_patients):
        """Generate a report of doctors, patients, and discharged patients."""
        print("-----Hospital Management Report-----")
        print("\nDoctors:")
        self.view(doctors)
        print(f"total number of doctors : {len(doctors)}")
        
        print("\nPatients:")
        self.view(patients)
        print(f"total number of patients : {len(patients)}")

        print("\nDischarged Patients:")
        self.view(discharged_patients)
        print(f"total number of discharged patients : {len(discharged_patients)}")
    
    def appointment_per_month(self,doctors):
        for doctor in doctors:
            a=len(doctor.appoint())
            print(f"Appointment per {doctor.full_name()}:{a} patients appointments:{doctor.appoint()} ")

    def update_details(self, op=None, new_val=None, secondary_val=None):
        """
        Allows the user to update and change username, password and address.
        Supports both CLI and GUI.
        """
        if op is None:
            print('Choose the field to be updated:')
            print(' 1 Username')
            print(' 2 Password')
            print(' 3 Address')
            try:
                op = int(input('Input: '))
            except ValueError:
                return False

        if op == 1:
            if new_val is None:
                username = input('Enter the new username: ')
                if username == input("Enter the new username again: "):
                    self.__username = username
                    return True
            else:
                self.__username = new_val
                return True
           
        elif op == 2:
            if new_val is None:
                password = input('Enter the new password: ')
                if password == input('Enter the new password again: '):
                    self.__password = password
                    return True
            else:
                self.__password = new_val
                return True

        elif op == 3:
            if new_val is None:
                self.__address = input('Enter the new address: ')
            else:
                self.__address = new_val
            return True

        return False

    def get_username(self):
        return self.__username

    def get_address(self):
        return self.__address

    def set_username(self, username):
        self.__username = username

    def set_address(self, address):
        self.__address = address
