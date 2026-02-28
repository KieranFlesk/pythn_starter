import os
from dotenv import load_dotenv

def load_env_variables():
    load_dotenv(override=True)
    for key, value in sorted(os.environ.items()):
        print(f"{key}={value}")

