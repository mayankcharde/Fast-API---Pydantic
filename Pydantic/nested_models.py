from pydantic import BaseModel

class Address(BaseModel):
    
    city: str
    state:str
    pin:str
    
    
class Patient(BaseModel):
    
    name:str
    gender: str
    age: int
    # HERE WE MAKE NESTED PYDNATIC CLASS 
    address : Address
    
# HERE WE ARE ADDING OUR CUSTOM INFORMATION
address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

#  GAINING ALL CUSTOM INFO TO ADDRESS CLASS
address1 = Address(**address_dict)

# ADDING OR NESTING CLASS TO MAIN CLASS 
patient_dict = {'name': 'nitish', 'gender': 'male', 'age': 35, 'address': address1}

# GAINING ALL CUSTOM INTO PATIENT CLASS 
patient1 = Patient(**patient_dict)

# ADDING ALL INFO
temp = patient1.model_dump()

print(temp)
# TYPE DICT
print(type(temp))