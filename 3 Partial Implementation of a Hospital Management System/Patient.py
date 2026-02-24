class Patient:
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, postcode, symptoms):
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__doctor = 'None'  
        self.__symptoms = symptoms

    def full_name(self):
        """Returns the full name of the patient (first name + surname)."""
        return f"{self.__first_name} {self.__surname}"
    
    def set_first_name(self, new_first_name):
        self.__first_name = new_first_name
        # return new_first_name

    def set_surname(self, new_surname):
        self.__surname = new_surname
        return new_surname    
    
    def get_surname(self):
        return self.__surname
    
    def get_doctor(self):
        return self.__doctor

    def get_age(self):
        return self.__age
    def set_age(self,new_age):
      self.__age=new_age

    def get_mobile(self):
        return self.__mobile
    def set_mobile(self,new_mobile):
         self.__mobile=new_mobile

    def get_postcode(self):
        return self.__postcode
    def set_postcode(self,new_postcode):
        self.__postcode=new_postcode

    def get_symptoms(self):
        return self.__symptoms
    def set_symptoms(self,new_symptoms):
        self.__symptoms=new_symptoms


    def get_doctor(self):
        """
        Returns the name of the doctor assigned to the patient.
        """
        return self.__doctor

    def link(self, doctor):
        """
        Links a doctor to the patient.
        Args:
            doctor (string): The full name of the doctor.
        """
        self.__doctor = doctor

    def add_symptom(self, symptom):
        """
        Adds a symptom to the patient's list of symptoms.
        Args:
            symptom (string): The symptom to add.
        """
    #     return self.__symptoms.append(symptom)
    # def view_symptom(self):
    #     self.

    def print_symptoms(self):
        """
        Prints all the symptoms of the patient.
        """
        if self.__symptoms:
            print("Symptoms:")
            for symptom in self.__symptoms:
                print(f"{symptom}")
        else:
            print("No symptoms recorded.")
            


    def __str__(self):
        """
        Returns a string representation of the patient.
        """
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}|{self.__symptoms:^20}'
