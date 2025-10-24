#!/usr/bin/env python3

import jwt # pip install pyjwt # https://pypi.org/project/PyJWT/
import argparse
import sys
import json
import logging
import datetime

class WeekendExec(Exception):
    pass
class AdminException(Exception):
    pass

def encode_JWT(payload, secretkey, audience=None):
    encoded = jwt.encode(payload, secretkey, algorithm="HS256")
    return encoded

def decode_JWT(token, secretkey, audience=None):
    try:
        decoded = jwt.decode(token, secretkey, audience= audience, algorithms=["HS256"]) #Decodes JWT
        return decoded
    #Check for if admin role
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired.")
    except jwt.DecodeError:
        raise Exception("Invalid token signature.")

def decode_JWT_from_file(filename, secretkey, audience):
    with open(filename, 'r', encoding='utf-8') as f:
        encoded_jwt = f.read()
    return decode_JWT(encoded_jwt, secretkey, audience)
    
def check_admin(dictionary):
    #Check for if admin role
    check = dictionary['Role']      
    if 'Admin' in check:        
        return "Admin"
    else:
        raise AdminException("No admin role")

def check_weekend(dictonary, weekday= None):
    if weekday < 5:
        return True
    elif weekday == 5:
        raise WeekendExec("No admin access on Saturday")
    else:
        raise WeekendExec("No admin access on Sunday")


def main():
    pass

if __name__ == "__main__":

    # Main check
    main()
    
    key= "qwertyuiopasdfghjklzxcvbnm123456"
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTAyNTYxMjIsImV4cCI6MTc0MTc5MjEyMiwiYXVkIjoid3d3LmV4YW1wbGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIk1hbmFnZXIiLCJQcm9qZWN0IEFkbWluaXN0cmF0b3IiXX0.lqgYmDm65-pSsbNImlmBc79BH_qWoXAKZhnEQ26S2pY"
    audience = "www.example.com"
    filename = "dic.txt"
    exampleDic = {
    "iss": "Online JWT Builder",
    "iat": 1710788666,
    "exp": 1742324666,
    "aud": "www.example.com",
    "sub": "jrocket@example.com",
    "GivenName": "Johnny",
    "Surname": "Rocket",
    "Email": "jrocket@example.com",
    "Role": [
        "Manager",
        "Project Administrator"
    ]
    }
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.rIedhwUxZrS7My_8vMBu9tqVg6Hsgtg4u3Ltl7IYpAA"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    check_weekend(decoded_jwt)