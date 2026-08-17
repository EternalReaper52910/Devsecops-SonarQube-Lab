from flask import Flask, request
import subprocess

app = Flask(__name__)

# Intentionally hardcoded credentials for the DevSecOps lab
USERNAME = "admin"
PASSWORD = "admin123"

@app.route("/")
def home():
    return "DevSecOps Security Scanning Demo"

@app.route("/run")
def run_command():
    command = request.args.get("command")

    # INTENTIONALLY VULNERABLE: command injection
    result = subprocess.check_output(
        command,
        shell=True,
        text=True
    )

    return result

if __name__ == "__main__":
    app.run()
