import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
OPENAI_KEY = os.getenv("OPENAI_KEY")

# keywords used for scanning Reddit + Quora
KEYWORDS = [
    "shoe cleaning",
    "clean sneakers",
    "white sneakers yellow",
    "sneaker laundry",
    "restore shoes",
    "dirty shoes clean",
    "shoe dry cleaning"
]
