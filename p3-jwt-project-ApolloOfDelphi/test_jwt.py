import pytest
from jwt_verify import decode_JWT, decode_JWT_from_file, check_admin, check_weekend, AdminException, WeekendExec

1
def test_decode_jwt_valid_jwt_admin(): 
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.rIedhwUxZrS7My_8vMBu9tqVg6Hsgtg4u3Ltl7IYpAA"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com"    
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    try:
        check_admin(decoded_jwt)
    except AdminException as error:
        pytest.fail(f"unexpected exception: {error}")

2
def test_decode_jwt_valid_jwt_admin_fromfile():
    token = "dic.txt"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT_from_file(token, secretkey, audience)    
    try:
        check_admin(decoded_jwt)
    except AdminException as error:
        pytest.fail(f"unexpected exception: {error}")

3
def test_check_admin_not_admin():
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIk1hbmFnZXIiLCJQcm9qZWN0IEFkbWluaXN0cmF0b3IiXX0.YCDLrIWc-NZvUxdhA4VQNIj9un_YpZKRaUTjeMHq8_g"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    with pytest.raises(AdminException) as error:        
        check_admin(decoded_jwt)
    assert str(error.value)=="No admin role"

4
def test_check_admin_not_admin_fromfile():
    token = "notdic.txt"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT_from_file(token, secretkey, audience)    
    with pytest.raises(AdminException) as error:        
        check_admin(decoded_jwt)
        assert str(error.value)=="No admin role"

5       
def test_check_audience_notadmin(): 
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIk1hbmFnZXIiLCJQcm9qZWN0IEFkbWluaXN0cmF0b3IiXX0.YCDLrIWc-NZvUxdhA4VQNIj9un_YpZKRaUTjeMHq8_g"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    assert decoded_jwt['aud'] == 'LukeZimmerersWebsite.com'

6    
def test_check_audience_admin():
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.rIedhwUxZrS7My_8vMBu9tqVg6Hsgtg4u3Ltl7IYpAA"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    assert decoded_jwt['aud'] == 'LukeZimmerersWebsite.com'

7
def test_JWT_notadmin():  
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIk1hbmFnZXIiLCJQcm9qZWN0IEFkbWluaXN0cmF0b3IiXX0.YCDLrIWc-NZvUxdhA4VQNIj9un_YpZKRaUTjeMHq8_g"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    assert decoded_jwt == {'iss': 'Online JWT Builder', 'iat': 1711506052, 'exp': 1743042052, 'aud': 'LukeZimmerersWebsite.com', 'sub': 'jrocket@example.com', 'GivenName': 'Johnny', 'Surname': 'Rocket', 'Email': 'jrocket@example.com', 'Role': ['Manager', 'Project Administrator']}

8
def test_JWT_admin(): 
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE0NzM5ODQsImV4cCI6MTc0MzAwOTk4NCwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.NnTMCl2vCB74WZ5Bo2gvJJs8Of1jdtVUh_mgUEIWPLo"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    assert decoded_jwt == {
    "iss": "Online JWT Builder",
    "iat": 1711473984,
    "exp": 1743009984,
    "aud": "LukeZimmerersWebsite.com",
    "sub": "jrocket@example.com",
    "GivenName": "Johnny",
    "Surname": "Rocket",
    "Email": "jrocket@example.com",
    "Role": [
        "Admin",
        "Project Administrator"
    ]
}
9
def test_main_weekday(): 
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.rIedhwUxZrS7My_8vMBu9tqVg6Hsgtg4u3Ltl7IYpAA"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    try:
        check_weekend(decoded_jwt, 2)
    except WeekendExec as error:
        pytest.fail(f"unexpected exception: {error}")

10 
def test_main_sunday(): 
    token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE3MTE1MDYwNTIsImV4cCI6MTc0MzA0MjA1MiwiYXVkIjoiTHVrZVppbW1lcmVyc1dlYnNpdGUuY29tIiwic3ViIjoianJvY2tldEBleGFtcGxlLmNvbSIsIkdpdmVuTmFtZSI6IkpvaG5ueSIsIlN1cm5hbWUiOiJSb2NrZXQiLCJFbWFpbCI6Impyb2NrZXRAZXhhbXBsZS5jb20iLCJSb2xlIjpbIkFkbWluIiwiUHJvamVjdCBBZG1pbmlzdHJhdG9yIl19.rIedhwUxZrS7My_8vMBu9tqVg6Hsgtg4u3Ltl7IYpAA"
    secretkey = "random secret key"
    audience = "LukeZimmerersWebsite.com" 
    decoded_jwt = decode_JWT(token, secretkey, audience)    
    with pytest.raises(WeekendExec) as error:        
        check_weekend(decoded_jwt, 6)
        assert str(error.value)=="No admin access on Sunday"
    