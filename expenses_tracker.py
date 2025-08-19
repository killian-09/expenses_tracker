"""Expenses Tracker: A simple CLI tool to track expenses in a JSON file."""
import json
import os
import sys


EXPENSES_FILE = 'expenses.json'


def add_expense():
    date = input("Enter the date (YYYY-MM-DD): ")   
    amount = float(input("Enter the amount: "))
    category = input("Enter the category: ")
    description = input("Enter a description: ")
    
    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    }
    if os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'r+', encoding='utf-8') as file:
            data = json.load(file)
            data.append(expense)
            file.seek(0)
            json.dump(data, file, indent=4)
    else:
        with open(EXPENSES_FILE, 'w', encoding='utf-8') as file:
            json.dump([expense], file, indent=4)

def view_expenses():
    if os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'r', encoding='utf-8') as file:
            data = json.load(file)
            if data:
                for expense in data:
                    print(
                        f"Date: {expense['date']}, "
                        f"Amount: {expense['amount']}, "
                        f"Category: {expense['category']}, "
                        f"Description: {expense['description']}"
                    )
            else:
                print("No expenses found.")
 
def show_total_expenses():
    if os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'r', encoding='utf-8') as file:
            data = json.load(file)
            total = sum(expense['amount'] for expense in data)
            print(f"Total expenses: {total}")
    else:
        print("No expenses found.")

def exit_program():
    print("Exiting the program.")
    exit()


while True:
    print("Expenses Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expenses")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        show_total_expenses()
    elif choice == '4':
        exit_program()
    else:
        print("Invalid choice, please try again.")