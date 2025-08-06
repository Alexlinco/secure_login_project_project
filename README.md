# 🔐 Secure Login System (Python)

## 📌 Project Overview
This project is a secure user login system built using Python. It demonstrates essential secure coding practices such as input validation and password hashing. The system allows users to register and log in through a command-line interface (CLI), storing credentials securely in a JSON file using the `bcrypt` library.

## 🎯 Project Objectives
- To design a secure and functional user login system.
- To implement password hashing instead of storing plain-text passwords.
- To enforce proper input validation for usernames and passwords.
- To simulate a real-world secure backend for user authentication.
- To demonstrate safe file handling and error-proof storage.
- To follow best practices in secure coding techniques.

## 🔧 Technologies Used
- **Python 3**
- **bcrypt** (for password hashing)
- **JSON** (for storing user data)
- **Regex** (for input validation)
- **CLI** (command-line interface)

## 🛡️ Security Features
- **Input Validation**: 
  - Usernames must be 4–16 characters and can contain only letters, numbers, and underscores.
  - Passwords must be at least 6 characters long.

- **Password Hashing**:
  - Passwords are never stored in plain text.
  - Uses `bcrypt` to hash and salt passwords before storing.

- **File Handling**:
  - User credentials are saved in `users.json`.
  - Handles the case when the file is missing or empty without crashing.

## 🚀 How to Run the Project

1. **Clone the Repository**  
   Open a terminal and run:
   ```bash
   git clone https://github.com/Alexlinco/secure-login.git
   cd secure-login

2. **Install Required Library**
   python3 -m venv venv
   source venv/bin/activate
   pip install bcrypt

3. **Run the Python Script**
   python3 secure_login.py
     
4. **Use the CLI Menu**
   Select:
       1 to Register
       2 to Login
       3 to Exit

## Testing
-    Registered valid users and attempted login with correct/incorrect passwords.
-    Tried invalid usernames and short passwords to test input validation.
-    Deleted or emptied users.json to verify file handling is safe.
-    Login was only successful when correct hashed credentials matched.

## File Structure
   secure-login/
   ├── secure_login.py     # Main script for login and registration
   ├── users.json          # JSON file where user data is stored
   └── README.md           # Project documentation (this file)

👨‍💻 Author
W00db3rry
GitHub: https://github.com/Alexlinco

