from enum import Enum

class ResponseSignals(Enum):
    FILE_TYPE_NOT_ALLOWED = "File type not allowed"
    FILE_SIZE_EXCEEDS_MAX_SIZE = "File size exceeds the maximum allowed size"
    FILE_UPLOADED_SUCCESSFULLY = "File uploaded successfully"
    FILE_UPLOADED_FAILED = "File uploaded failed"
    FILE_VALIDATION_FAILED = "File validation failed"
    FILE_VALIDATION_SUCCESSFUL = "File validation successful"