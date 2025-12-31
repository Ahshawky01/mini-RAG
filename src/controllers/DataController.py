from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals
from .ProjectController import ProjectController
import re
import os

class DataController(BaseController):

    def __init__(self) -> None:
        super().__init__()
        self.size_scale = 1048576 # 1MB
    
    def validate_uploaded_file(self, project_id: str, file: UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False,ResponseSignals.FILE_TYPE_NOT_ALLOWED.value
        if file.size > self.app_settings.FILE_MAX_SIZE:
            return False,ResponseSignals.FILE_SIZE_EXCEEDS_MAX_SIZE
        return True,ResponseSignals.FILE_UPLOADED_SUCCESSFULLY


    def generate_unique_file_name(self, original_file_name: str, project_id: str):
        random_key = self.generate_random_string()
        project_dir_path = ProjectController().get_project_path(project_id=project_id)
        cleaned_file_name = self.get_clean_file_name(original_file_name=original_file_name)
        new_file_path = os.path.join(
            project_dir_path,
            random_key+"_" + cleaned_file_name
            )
        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(
                project_dir_path,
                random_key+"_" + cleaned_file_name
            )
        return new_file_path


    def get_clean_file_name(self, original_file_name: str):
        # remove all special characters and spaces from the file name
        cleaned_file_name = re.sub(r'[^\w.]', '', original_file_name.strip())
        # replace spaces with underscores
        cleaned_file_name = cleaned_file_name.replace(" ", "_")
        # return the cleaned file name
        return cleaned_file_name