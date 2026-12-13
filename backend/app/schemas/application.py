from enum import StrEnum

from pydantic import BaseModel, Field

# Define the Application model status
# StrEnum: define enumeration of string values
# ApplicationStatus.STARRED.value will return "Starred"
class ApplicationStatus(StrEnum):
    STARRED = "Starred"
    APPLIED = "Applied"
    ONGOING = "Ongoing"
    ENDED = "Ended"
    SUCCEEDED = "Succeeded"

# Create a Pydantic model for base application
class ApplicationBase(BaseModel):

    # At least one character required
    job_name: str = Field(min_length=1)
    company: str = Field(min_length=1)

    link: str = ""
    status: ApplicationStatus = ApplicationStatus.STARRED
    description: str = ""


# Inheritance from ApplicationBase 
class ApplicationCreate(ApplicationBase):
    pass


# Inheritance from ApplicationBase
# In the response, the id field created by the backend is added to the model
class ApplicationResponse(ApplicationBase):
    id: int