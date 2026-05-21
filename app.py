from pymongo import MongoClient
from config import MONGO_URI, DB_NAME, COLLECTION_NAME
import os

# --- CONNECT ---
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


# --- FUNCTIONS ---
def create_user():
    name = input("Enter name: ")
    age = int(input("Enter age: "))

    user = {"name": name, "age": age}
    result = collection.insert_one(user)

    print(f"User created with ID: {result.inserted_id}")


def view_users():
    print("\nUsers List:")
    users = collection.find()

    for user in users:
        print(f"- Name: {user['name']}, Age: {user['age']}")


def update_user():
    name = input("Enter name to update: ")
    new_age = int(input("Enter new age: "))

    result = collection.update_one(
        {"name": name},
        {"$set": {"age": new_age}}
    )

    if result.modified_count > 0:
        print("User updated")
    else:
        print("User not found")


def delete_user():
    name = input("Enter name to delete: ")

    result = collection.delete_one({"name": name})

    if result.deleted_count > 0:
        print("User deleted")
    else:
        print("User not found")


# --- MENU LOOP ---
def main():
    while True:
        print("\n=== MongoDB CLI App ===")
        print("1. Create User")
        print("2. View Users")
        print("3. Update User")
        print("4. Delete User")
        print("5. Exit")

        choice = input("Select option: ")

        if choice == "1":
            create_user()
        elif choice == "2":
            view_users()
        elif choice == "3":
            update_user()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid option, try again.")


# --- RUN ---
if __name__ == "__main__":
    main()