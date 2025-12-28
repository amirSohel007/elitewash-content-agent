import pymongo
from config import MONGO_URL

client = pymongo.MongoClient(MONGO_URL)
db = client.elitewash

Drafts = db.drafts
