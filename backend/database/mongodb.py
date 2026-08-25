from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# MongoDB Atlas Connection
client = MongoClient(os.getenv("MONGODB_URI"))

# Select Database
database = client[os.getenv("DATABASE_NAME")]

# Collections
meeting_collection = database[os.getenv("COLLECTION_NAME")]
user_collection = database["users"]