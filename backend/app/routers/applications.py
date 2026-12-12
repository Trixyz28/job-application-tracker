from fastapi import APIRouter

# Create a group of endpoints
router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


@router.get("")
def get_applications():
    return []