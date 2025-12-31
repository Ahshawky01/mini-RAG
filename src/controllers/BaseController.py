from helpers.config import get_settings,Settings
import os
import random
import string
class BaseController:
    
    def __init__(self) -> None:
        # get the app settings
        self.app_settings = get_settings()
        # get the base directory of the project
        self.base_dir = os.path.dirname(os.path.dirname(__file__))
        # get the files directory
        #self.files_dir = self.base_dir + '/' + 'assets/files'
        self.files_dir = os.path.join(
            self.base_dir,
             'assets/files')

    def generate_random_string(self, length: int = 10):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    