from datetime import datetime
from bson import ObjectId
from database.mongodb import meeting_collection


# ---------------- Save Meeting ---------------- #

def save_meeting(meeting_data: dict):

    document = meeting_data.copy()
    document["created_at"] = datetime.utcnow()

    result = meeting_collection.insert_one(document)

    return str(result.inserted_id)


# ---------------- Get All Meetings ---------------- #

def get_all_meetings():

    meetings = []

    for meeting in meeting_collection.find():
        meeting["_id"] = str(meeting["_id"])
        meetings.append(meeting)

    return meetings


# ---------------- Get Single Meeting ---------------- #

def get_meeting_by_id(meeting_id: str):

    meeting = meeting_collection.find_one(
        {"_id": ObjectId(meeting_id)}
    )

    if meeting:
        meeting["_id"] = str(meeting["_id"])

    return meeting


# ---------------- Search Meetings ---------------- #

def search_meetings(keyword: str):

    query = {
        "$or": [
            {"summary": {"$regex": keyword, "$options": "i"}},
            {"transcript": {"$regex": keyword, "$options": "i"}},
            {"discussion_topics": {"$regex": keyword, "$options": "i"}}
        ]
    }

    meetings = []

    for meeting in meeting_collection.find(query):
        meeting["_id"] = str(meeting["_id"])
        meetings.append(meeting)

    return meetings