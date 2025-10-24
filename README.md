
# CYB-2013 Project 3 — JSON Web Token Authorization & Security Testing

## Objective

This project focused on decoding and verifying JSON Web Tokens (JWTs) to authenticate users and enforce access control.  
In the second part, comprehensive unit testing was implemented to detect security violations and validate authorization logic, including an added no admin on weekends policy.

The assignment built core skills in authentication, cryptographic validation, and secure code testing.

---

## Skills Learned

* Understanding **JWT structure and cryptographic validation**
* Implementing **secure authorization checks** in Python
* Writing **custom exception classes** for error handling
* Building **modular, testable Python code**
* Using **pytest and pytest-cov** for coverage-driven development
* Incorporating **logging** and best practices for secure exits (`sys.exit()`)

---
## Tools used

* Python 3.x
* PyJWT (JWT encoding/decoding)
* pytest & pytest-cov
* argparse
* logging

---

## Project Overview

### Part 1: JWT Decoder

Developed a Python program that:
* Accepts a JWT input from the command line or a file  
* Decodes and verifies the token signature using HMAC (HS256)  
* Validates audience claims  
* Ensures only users with the **“Admin”** role have access  
* Displays token claims if verification succeeds  

If the token lacks the Admin role, the program raises a custom `AdminException`.

### Part 2: Unit Testing & Security Policy

Expanded functionality to include:
* A security restriction preventing Admin access on **Saturday and Sunday**
* A suite of **10+ pytest unit tests** achieving **80%+ code coverage**
* Tests for:
  * Admin vs non-admin access
  * Token validation and expiration
  * File-based JWT input
  * Audience correctness
  * Weekend access denial

---

## Implemented Functions

| Function | Description |
| -------- | ------------ |
| `decode_JWT(token, secretkey, audience)` | Verifies a JWT’s integrity and returns decoded claims. |
| `decode_JWT_from_file(filename, secretkey, audience)` | Reads and decodes a JWT from a local file. |
| `check_admin(dictionary)` | Validates that the “Role” claim contains `Admin`. Raises `AdminException` if not. |
| `check_weekend(dictionary, weekday)` | Restricts admin access on weekends; raises `WeekendExec` if Saturday or Sunday. |
| `encode_JWT(payload, secretkey)` | Generates a signed JWT for testing and validation. |


---


## What I Learned

* How JWTs are constructed, signed, and verified
* The importance of role-based access control
* How to design code to be testable and secure
* Real-world testing patterns for authentication systems
* Enforcing temporal access controls (restricting access by day)

---

## Credits

* Project provided by: University of Tulsa — CYB-2013: Secure Programming made by Dr. Tyler Moore
* Instructor: Dr. Pei
* Implementation and testing by **Harrison “Luke” Zimmerer**
  
---
