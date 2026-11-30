import json


def validate_users():
    with open("data/processed/clean_users.json", "r") as file:
        users = json.load(file)

    valid_users = []

    for user in users:
        if user.get("id") and user.get("name") and user.get("email"):
            valid_users.append(user)

    print("Total users:", len(users))
    print("Valid users:", len(valid_users))
    print("Invalid users:", len(users) - len(valid_users))


if __name__ == "__main__":
    validate_users()
