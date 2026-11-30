import requests
import json
import os

# os.makedirs("Lesson_08_API_ETL_Project/data/raw", exist_ok=True)
def extract_data():
    url="https://jsonplaceholder.typicode.com/users"

    response=requests.get(url, timeout=10)

    response.raise_for_status()

    data=response.json()

    print(len(data))

    # for user in data:
    #         print("Name:", user["name"])
    #         print("Email:", user["email"])
            
    with open("data/raw/users.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Raw data saved successfully!")
    
# extract_data()

if __name__=="__main__":
    extract_data()
