# Import modules
from fastapi import APIRouter, HTTPException, Response

# Import Pydantic models
from app.schemas.application import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationStatus,
    ApplicationUpdate
)

# Create a group of endpoints
router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


# Mock data for applications
applications = [
    {
        "id": 1,
        "user_id": 1,
        "job_name": "Junior Software Engineer",
        "company": "Company A",
        "link": "",
        "status": "Applied",
        "description": "Backend development"
    },
    {
        "id": 2,
        "user_id": 1,
        "job_name": "Junior Data Engineer",
        "company": "Company B",
        "link": "",
        "status": "Starred",
        "description": "Data pipeline development"
    },
    {
        "id": 3,
        "user_id": 1,
        "job_name": "AI Engineer",
        "company": "Company C",
        "link": "",
        "status": "Ongoing",
        "description": "NLP applications"
    }
]

# Function to find an application by ID
def find_application_by_id(application_id: int):
    for application in applications:
        if application["id"] == application_id:
            return application

    raise HTTPException(
        status_code=404,
        detail="Application not found"
    )


# Define API endpoint for applications
@router.get("", response_model=list[ApplicationResponse])
def get_applications(
    # parameter optional: string or None, default None
    job_name: str | None = None,
    company: str | None = None,
    status: ApplicationStatus | None = None
):
    results = applications

    # if parameter = None, return all applications
    if job_name is None and company is None and status is None:
        return applications

    # Filter job name by case-insensitive substring match
    if job_name is not None:
        results = [
            application
            for application in results
            if job_name.casefold() in application["job_name"].casefold()
        ]

    # Filter company by case-insensitive substring match
    if company is not None:
        results = [
            application
            for application in results
            if company.casefold() in application["company"].casefold()
        ]

    # Filter status by exact match
    if status is not None:
        results = [
            application
            for application in results
            if application["status"] == status
        ]

    # if parameter is not None, return applications with the specified criteria
    return results


# Define API endpoint for a specific application by ID
@router.get("/{application_id}", response_model=ApplicationResponse)
# Type hint int to convert and validate the received value
# If parameter value invalid, FastAPI will return a 422 Unprocessable Entity error
def get_application(application_id: int):
    application = find_application_by_id(application_id)

    return application


# Define API endpoint for creating a new application
@router.post("", response_model=ApplicationResponse, 
             status_code=201 # Status code 201: resource created successfully
             )
def create_application(application: ApplicationCreate):
    new_id = max(
        (a["id"] for a in applications),
        default=0
    ) + 1

    new_application = {
        "id": new_id,
        "user_id": 1,
        # Convert Pydantic model to Python dictionary compatible with JSON
        # **: dictionary unpacking operator, converts the dictionary into keyword arguments
        # model_dump returns all attributes of the model, including those initialized with default values
        # if exclude_unset=True, returns only attributes explicitly set during initialization
        **application.model_dump(mode="json")
        # application.model_dump(exclude_unset=True) # 
    }

    applications.append(new_application)

    return new_application

# Define API endpoint for updating an existing application
@router.patch("/{application_id}", response_model=ApplicationResponse)
def update_application(
    application_id: int,
    application: ApplicationUpdate
):
    existing_application = find_application_by_id(application_id)

    # partial update: only update fields that are explicitly set in the request body
    update_data = application.model_dump(
        mode="json",
        exclude_unset=True
    )

    existing_application.update(update_data)

    return existing_application

# Define API endpoint for deleting an application
@router.delete("/{application_id}", status_code=204)
def delete_application(application_id: int):
    existing_application = find_application_by_id(application_id)

    applications.remove(existing_application)

    return Response(status_code=204)
