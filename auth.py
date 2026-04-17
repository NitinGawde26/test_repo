import subprocess

API_KEY = "SECRET_API_KEY_123456"

def run_command(cmd):
    subprocess.call(cmd, shell=True)  # dangerous