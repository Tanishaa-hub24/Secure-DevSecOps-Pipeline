import subprocess

name = input("Enter your name: ")

# Intentionally insecure command execution
subprocess.call("echo Hello " + name, shell=True)
