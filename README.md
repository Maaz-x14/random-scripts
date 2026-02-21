# GitHub Unfollow Script

This Python script helps you **unfollow all GitHub accounts except those in your whitelist**.  
Useful for cleaning up your following list while keeping important connections.

## Features

- Fetches **all following users** (handles pagination).
- Unfollows everyone **not in your whitelist**.
- Simple and lightweight, using the GitHub REST API.

## Requirements

- Python 3.x
- `requests` library (`pip install requests`)
- GitHub **Personal Access Token** (classic)

## Usage

1. Replace `USERNAME` and `TOKEN` in the script with your GitHub username and token.
2. Add usernames you want to keep in the `WHITELIST` set.
3. Run the script:

   ```bash
   python unfollow.py
