from pydantic import EmailStr, BaseModel, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    # ANNOTED IS USED WHEN WE PROVIDE ANY DESC ALSO WE ADD FIELD 
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    # EMAILSTR CHECK EMAIL PROPERLY 
    email: EmailStr
    #  URL CHECKER 
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]
    
    
def update_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

    
patient_info =patient_info = {'name':'mayank', 'email':'abc@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': 75.2,'allergies':['helllo','haha'],'contact_details':{'phone':'2353462'}}  
# DOBLE STAR MEANS GAINING PROPERTY OF ABOVE 
patient1 = Patient(**patient_info)

update_patient_data(patient1)