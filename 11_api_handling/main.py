import requests

def fetch_users():
    url = "https://api.freeapi.app/api/v1/public/randomusers?page=1&limit=10"
    res = requests.get(url)
    val = res.json()
    
    if val.get("success"):
        return val
    else:
        raise Exception("Faild to fetch users")

def main():
    try:
        users = fetch_users()
        for user in users.get("data").get("data"):
            print(f"{user.get("name").get("title")} {user.get("name").get("first")} {user.get("name").get("last")}")
    except Exception as e:
        print(str(e))
    
if __name__ == "__main__":
    main()
