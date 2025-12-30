import os
from dotenv import load_dotenv
load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

KEYWORDS = [
    "shoe cleaning", "white sneakers clean",
    "restore shoes", "dirty shoes cleaning",
    "sneaker laundry", "shoe dry cleaning"
]
