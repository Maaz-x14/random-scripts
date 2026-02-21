import requests

# GitHub username and personal access token (classic token recommended)
USERNAME = "YOUR_USERNAME"
TOKEN = "YOUR_GITHUB_TOKEN_WITH users:follow access"

# List of usernames you want to KEEP following
WHITELIST = {"username1", "username2", "username3"}

# GitHub API base URL
API_URL = "https://api.github.com"

def get_all_following(username, token):
    """
    Fetch the complete list of accounts the user is following.
    Handles pagination since GitHub API returns only 30 results per page.
    """
    following = []
    page = 1

    while True:
        response = requests.get(
            f"{API_URL}/users/{username}/following",
            auth=(username, token),
            params={"per_page": 100, "page": page}  # max 100 per page
        )

        if response.status_code != 200:
            print("Error fetching following list:", response.json())
            break

        data = response.json()
        if not data:  # no more pages
            break

        following.extend([user["login"] for user in data])
        page += 1

    return following

def unfollow_users(username, token, whitelist):
    """
    Unfollow all users not in the whitelist.
    """
    following = get_all_following(username, token)

    for user in following:
        if user not in whitelist:
            unfollow_url = f"{API_URL}/user/following/{user}"
            unfollow_response = requests.delete(unfollow_url, auth=(username, token))

            if unfollow_response.status_code == 204:
                print(f"Unfollowed {user}")
            else:
                print(f"Failed to unfollow {user}: {unfollow_response.json()}")

if __name__ == "__main__":
    unfollow_users(USERNAME, TOKEN, WHITELIST)
