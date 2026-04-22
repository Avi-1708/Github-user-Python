import requests

def get_user_info(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url)

    if response.status_code != 200:
        print("Error: User not found or API issue")
        return
    
    data = response.json()

    print("\nUSER INFO")
    print("Username: ", data.get("login"))
    print("Name: ", data.get("name"))
    print("Bio: ", data.get("bio"))
    print("Location: ", data.get("location"))
    print("Folllowers: ", data.get("followers"))
    print("Following: ", data.get("following"))
    print("Public Repos: ", data.get("Public Repos"))

def get_repositories(username):
    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url)

    if response.status_code != 200:
        print("Error fetching repositories")

    repos = response.json()

    print("\n REPOSITORIES:")
    for repo in repos:
        print("-", repo.get("name"))

username = input("Enter GitHub username: ")

get_user_info(username)
get_repositories(username)