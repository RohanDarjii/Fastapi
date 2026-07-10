import json

file_path ='/Users/rohandarji/Fastapi/src/data/data.json'
def get_all_personal_info():
    # Function to retrieve all personal information
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

def create_info(info):
    # Function to create new personal information
    with open(file_path, 'w') as f:
        json.dump(info,f)
    
  