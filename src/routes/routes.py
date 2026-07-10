from logging import info

from fastapi import APIRouter
from Dtos.PersonSchema import PersonSchema
from src.utils.utils import create_info, get_all_personal_info
router = APIRouter()

@router.get("/")
def get_personal_info():
    return get_all_personal_info()

 
@router.get("/{id}")
def get_personal_info_by_id(id: int):
    data = get_all_personal_info()
    for person in data:
        if person["id"] == id:
            return person
    return {"message": "Person not found", "status_code": 404}

@router.post("/create")
def create_personal_info(person: PersonSchema):
    persons = get_all_personal_info()
    person = persons.model_dump(person)
    person["id"] = len(persons) + 1  # Assign a new ID
    persons.append(person)
    create_info(persons)
    return {"message": "Personal information created successfully"}

@router.put("/update/{id}")
def update_personal_info(id: int, updated_person: PersonSchema):
    persons = get_all_personal_info()
    for index, person in enumerate(persons):
        if person["id"] == id:
            updated_person_data = updated_person.model_dump()
            updated_person_data["id"] = id  # Ensure the ID remains the same
            persons[index] = updated_person_data
            create_info(persons)
            return {"message": "Personal information updated successfully"}
    return {"message": "Person not found", "status_code": 404}  