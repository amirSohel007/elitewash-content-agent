import pymongo
from config import MONGO_URL

client = pymongo.MongoClient(MONGO_URL)
db = client.elitewash_dev

Drafts = db.drafts
