
import requests

def get_random_user():
    url = "https://randomuser.me/api/"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        user = data["results"][0]

        name = f"{user['name']['first']} {user['name']['last']}"
        email = user["email"]
        country = user["location"]["country"]

        print("Random User Information")
        print("-" * 25)
        print("Name:", name)
        print("Email:", email)
        print("Country:", country)

    except requests.RequestException as e:
        print("Error:", e)

if __name__ == "__main__":
    get_random_user()