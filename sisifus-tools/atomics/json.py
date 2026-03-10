import json
from json.decoder import JSONDecodeError
from temple.internal.messages import error_message, warning_message

class JSON:
    def __init__(self, path):
        self.path = path
    
    def content(self):
        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                content = json.load(f)
                return content
            
        except FileNotFoundError:
            error_message(f"'config.json' for package '{self.package_name}' not found.")
        except JSONDecodeError:
            error_message(f"'config.json' for package '{self.package_name}' is empty.")
    
    