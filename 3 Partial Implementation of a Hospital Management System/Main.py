# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    """
    the main function to be ran when the program runs
    """

    # Initialising the actors
    admin = Admin('admin','123','B1 1AB') # username is 'admin', password is '123'
    doctors = [Doctor('John','Smith','Internal Med.'), Doctor('Jone','Smith','Pediatrics'), Doctor('Jone','Carlos','Cardiology')]
    patients = [Patient('Sara','Smith', 20, '07012345678','B1 234','heart pain'), Patient('Mike','Jones', 37,'07555551234','L2 2AB','Head ache'), Patient('Daivd','Smith', 15, '07123456789','C1 ABC','vain pain')]
    discharged_patients = []

  



    # keep trying to login tell the login details are correct
    while True:
        if admin.login():
            running = True # allow the program to run
            break
        else:
            print('Incorrect username or password.')

    while running:
        # print the menu
        print('Choose the operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- Discharge patients')
        print(' 3- View discharged patient')
        print(' 4- View patient of  same family')
        print(' 5- Add new patient')
        print(' 6- Assign doctor to a patient')
        print(" 7- Update admin details") 
        print(' 8- assign_appointments')
        print( "9- relocate patient to another doctor")
        print( '10-Hospital Management Report')
        print( '11-update patient')
        print(' 12-View patient')
        print(' 13-Total number of appointments per month per doctor')
        print(' 14-Quit')
        print(' 15-Load GUI')

        # get the option
        op = input('Option: ')

        if op == '1':
            # 1- Register/view/update/delete doctor
         #ToDo1
          admin.doctor_management( doctors)
         



        elif op == '2':
            # 2- View or discharge patients
            #ToDo2
           
                    #ToDo3
            admin.discharge(patients, discharged_patients)
                 

               
        
        elif op == '3':
            # 3 - view discharged patients
            admin.view_discharge(discharged_patients)

        elif op == '4':
            admin.group_family(patients)    

         

        elif op == '5':
            # 4- Assign doctor to a patient
            admin.add_patient(patients)
            
        elif op == '6':
            
            admin.assign_doctor_to_patient(patients, doctors)

            # 5- Update admin detais
           

        elif op == '7':
             admin.update_details()
          
 

        elif op == '8':
            # 6 - Quit
             admin.appointments(doctors)

           
            #ToDo5\

        elif op == '9':
            # 9 - Add new patient
             admin.relocate_doctor(patients,doctors)
            
            
            
        
        elif op == '10':
              admin.generate_report(doctors, patients, discharged_patients)
           
        elif op=='11':
            admin.update_patient(patients)
            

        elif op == '12':
        #   admin.view_assign_doctor(patients)
         admin.view_patients(patients)

        
           
        elif op == '13':
             admin.appointment_per_month(doctors)

        elif op == '14':
             # 14 - Quit
            running = False 
            print("you executed ")   

        elif op == '15':
            from Gui import HospitalGUI
            gui = HospitalGUI(admin, doctors, patients, discharged_patients)
            gui.run()



        else:
        # the user did not enter an option that exists in the menu
          print('Invalid option. Try again')

        with open("patients_list.txt", "w") as file:
            file.write("ID |         Name         |  Age  |    Phone    |  Postcode  | Symptoms \n")
            file.write("----------------------------------------------------------\n")
            for idx, patient in enumerate(patients, start=1):
                file.write(f"{idx:<3}| {patient.full_name():<20} | {patient.get_age():<5} | {patient.get_mobile():<10} | {patient.get_postcode()}    |  {patient.get_symptoms()} \n")
        print("Patient list has been written to patients_list.txt")  


if __name__ == '__main__':
    main()
