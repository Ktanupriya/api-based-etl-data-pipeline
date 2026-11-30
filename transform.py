import requests
import os
import json

def transform_data():
    with open("data/raw/users.json", "r") as file:
        data=json.load(file)
        transformed_users=[]
        for user in data:
            transformed_users.append(
                {
                    "id":user["id"],
                    "name":user["name"],
                    "email":user["email"],
                    "city":user["address"]["city"],
                    "company":user["company"]["name"]
                }
            )
                
            
    print("Total transformed users:", len(transformed_users))

    # for user in transformed_users:
    #     print(user)
        
    # print(transformed_users)

    import os

    os.makedirs("data/processed", exist_ok=True)

    with open("data/processed/clean_users.json", "w") as file:
        json.dump(transformed_users, file, indent=4)

    print("Transformed data saved successfully!")
    
# transform_data()
