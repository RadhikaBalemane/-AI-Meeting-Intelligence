from pydantic import BaseModel


class MeetingRequest(BaseModel):
    meeting_title: str
    speaker: str