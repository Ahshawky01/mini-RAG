from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals
import os
class ProjectController(BaseController):
    def __init__(self):
        super().__init__()


    def get_project_path(self, project_id: str):
        # get the project directory path by joining the files directory path and the project id
        project_dir = os.path.join(self.files_dir, project_id)
        # if the project directory does not exist, create it
        if not os.path.exists(project_dir):
            # create the project directory
            os.makedirs(project_dir)
        return project_dir