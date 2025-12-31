from fastapi import FastAPI, APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings,Settings
from controllers import DataController
from controllers import ProjectController
import aiofiles
from models import ResponseSignals
import logging

logger = logging.getLogger('uvicorn.error')

data_router = APIRouter(
    prefix="/api/v1/data", # base prefix for all routes in this router
    tags=["api_v1","data"] # tags for the router
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile,
                        app_settings: Settings = Depends(get_settings)):
    
    data_controller_obj = DataController()
    # Validate the file properties
    is_valid,result_signal = data_controller_obj.validate_uploaded_file(project_id=project_id, file=file)
    if not is_valid:
        return JSONResponse(
            content={"message":result_signal},
            status_code=status.HTTP_400_BAD_REQUEST)
    # Create the project directory if it doesn't exist
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    # Generate the unique file name
    unique_file_name = data_controller_obj.generate_unique_file_name(original_file_name=file.filename, project_id=project_id)
    # Create the file path
    file_path = os.path.join(project_dir_path, unique_file_name)
    # Upload the file
    try:
        async with aiofiles.open(file_path, mode="wb") as f: # asynchronous file operations
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE): # read the file in chunks of size app_settings.FILE_DEFAULT_CHUNK_SIZE
                await f.write(chunk) # write the file in chunks
    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        return JSONResponse(
            content={"signal":ResponseSignals.FILE_UPLOAD_FAILED.value},
            status_code=status.HTTP_400_BAD_REQUEST)

    # Return the success signal
    return JSONResponse(
        content={"signal":ResponseSignals.FILE_UPLOADED_SUCCESSFULLY.value})  