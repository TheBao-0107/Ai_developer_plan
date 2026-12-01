from pathlib import Path
import json

path = Path("userinfo.json")
if path.exists():
    userinfo = json.loads(path.read_text())
    if input(f"Are you {userinfo['name']}?\n1:Yes 2:No\n") != "1":
        username = input("What is your name? ")
        age = input("What is your age? ")
        sex = input("What is your sex? ")
        user_info = {"name": username, "age": age, "sex": sex}
        contents = json.dumps(user_info)
        path.write_text(contents)
        print(f"We'll remember you when you come back, {username}!")
    else:
        print(f"Welcome back, {userinfo['name']}!")
else:
    username = input("What is your name? ")
    age = input("What is your age? ")
    sex = input("What is your sex? ")
    user_info = {"name": username, "age": age, "sex": sex}
    contents = json.dumps(user_info)
    path.write_text(contents)
    print(f"We'll remember you when you come back, {user_info['name']}!")
