import os

from dotenv import load_dotenv

load_dotenv()


#ask if every url or api route should be in the config file
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000/")
USER_EMAIL = os.getenv("USER_EMAIL", "bob@example.com")
USER_PASSWORD = os.getenv("USER_PASSWORD", "Password123!")
