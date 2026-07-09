# CodeAlpha - Secure Coding Review

## Internship
CodeAlpha Cyber Security Internship

## Task
Secure Coding Review

## Objective
The objective of this project is to identify security vulnerabilities in a simple login application and implement secure coding practices to improve its security.

## Files

### vulnerable_login.py
A login program containing common security vulnerabilities.

### secure_login.py
An improved version that uses SHA-256 hashing for password verification.

### security_review.txt
A document describing the identified vulnerabilities and recommendations.

## Vulnerabilities Found
- Hardcoded credentials
- Plain-text password comparison
- No input validation
- No login attempt limit

## Improvements
- Password hashing using SHA-256
- Better authentication logic
- Secure coding recommendations

## Technologies Used
- Python 3
- hashlib

## Run

```bash
python vulnerable_login.py
```

or

```bash
python secure_login.py
```

## Author

Kavya Pallikonda