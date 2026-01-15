import os
import uuid
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException

from app.api.deps import get_current_user
from app.core.database import get_db

router = APIRouter(prefix="/users", tags=["users"])

UPLOAD_DIR = "app/static/profile_photos"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/profile-photo")
def upload_profile_photo(
    file: UploadFile = File(...),
    user=Depends(get_current_user),
    db=Depends(get_db),
):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid image type")

    extension = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{extension}"
    filepath = os.path.join(UPLOAD_DIR, filename)

    with open(filepath, "wb") as buffer:
        buffer.write(file.file.read())

    user.profile_image_url = f"/static/profile_photos/{filename}"
    db.commit()

    return {"profile_image_url": user.profile_image_url}