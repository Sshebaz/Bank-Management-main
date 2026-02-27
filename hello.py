import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'   # JSON file where all account data is stored
    
    @classmethod
    def load_data(cls):
        """Load all users data from JSON file"""
        if Path(cls.database).exists():
            with open(cls.database, 'r') as fs:
                return json.load(fs)
        return []   # Return empty list if file doesn't exist

    @classmethod
    def __save_data(cls, data):
        """Save updated data back to JSON file"""
        with open(cls.database, 'w') as fs:
            json.dump(data, fs, indent=4)

    @classmethod
    def __generate_account_number(cls):
        """Generate random account number (letters + digits + symbol)"""
        chars = random.choices(string.ascii_letters, k=3) + \
                random.choices(string.digits, k=3) + \
                random.choices("!@#$%^&*", k=1)
        random.shuffle(chars)
        return ''.join(chars)

    @classmethod
    def create_account(cls, name, age, email, pin):
        """Create new bank account and store in JSON"""
        data = cls.load_data()

        # Validate age and PIN
        if age < 18 or len(str(pin)) != 4:
            return None, "Age must be 18+ and PIN should be 4 digits"

        acc_no = cls.__generate_account_number()

        # Create user dictionary
        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo.": acc_no,
            "balance": 0
        }

        data.append(user)           # Add new user
        cls.__save_data(data)       # Save to file
        return user, "Account created successfully"

    @classmethod
    def find_user(cls, acc_no, pin):
        """Find and return a user using account number and PIN"""
        data = cls.load_data()
        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                return user
        return None

    @classmethod
    def deposit(cls, acc_no, pin, amount):
        """Deposit money into user account"""
        data = cls.load_data()

        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:

                # Check deposit limit
                if 0 < amount <= 10000:
                    user['balance'] += amount
                    cls.__save_data(data)   # Save updated balance
                    return True, "Deposit successful"

                return False, "Amount must be between 1 and 10000"

        return False, "Invalid account or PIN"

    @classmethod
    def withdraw(cls, acc_no, pin, amount):
        """Withdraw money from user account"""
        data = cls.load_data()

        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:

                # Check if balance is sufficient
                if user['balance'] >= amount:
                    user['balance'] -= amount
                    cls.__save_data(data)   # Save updated balance
                    return True, "Withdrawal successful"

                return False, "Insufficient balance"

        return False, "Invalid account or PIN"

    @classmethod
    def update_user(cls, acc_no, pin, name=None, email=None, new_pin=None):
        """Update user details (name, email, or PIN)"""
        data = cls.load_data()

        for user in data:
            if user['accountNo.'] == acc_no and user['pin'] == pin:

                # Update only provided values
                user['name'] = name or user['name']
                user['email'] = email or user['email']
                user['pin'] = int(new_pin) if new_pin else user['pin']

                cls.__save_data(data)
                return True, "User details updated"

        return False, "User not found"

    @classmethod
    def delete_user(cls, acc_no, pin):
        """Delete user account permanently"""
        data = cls.load_data()

        for i, user in enumerate(data):
            if user['accountNo.'] == acc_no and user['pin'] == pin:
                data.pop(i)          # Remove user from list
                cls.__save_data(data)
                return True, "Account deleted"

        return False, "Account not found"
