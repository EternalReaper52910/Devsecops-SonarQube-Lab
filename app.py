import os
import subprocess


USERNAME = os.getenv("APP_USERNAME")
PASSWORD = os.getenv("APP_PASSWORD")
API_KEY = os.getenv("API_KEY")


def calculate(a, b):
    return a + b


def run_command(command):
    return subprocess.run(
        command,
        shell=False,
        capture_output=True,
        text=True
    )


def login(username, password):
    if username == USERNAME and password == PASSWORD:
        return "Login successful"
    return "Invalid credentials"


if __name__ == "__main__":
    print("DevSecOps Security Scanning Demo")

    username = os.getenv("APP_USERNAME", "")
    password = os.getenv("APP_PASSWORD", "")

    print(login(username, password))
    print(calculate(2, 2))
