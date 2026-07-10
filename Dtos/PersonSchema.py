from pydantic import BaseModel

class PersonSchema(BaseModel):
    first_name: str
    last_name: str
    age: int
    gender: str
    email: str
    phone: int
    occupation: str
    company: str
    salary: int
    department: str
    city: str
    state: str
    country: str
    address: str
    postal_code: int
    date_of_birth: str
    marital_status: str
    education: str
    skills: list
    is_active: bool