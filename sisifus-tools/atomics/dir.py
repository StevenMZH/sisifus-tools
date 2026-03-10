import os
from typing import List, Dict, Any
from temple.internal.messages import warning_message


class DIR:
    def __init__(self, path:str):
        self.path = path
        self.name = os.path.basename(path)
    
    # Contained Files
    def file_names(self) -> List[str]:
        filenames = [file for file in os.listdir(self.path) if os.path.isfile(os.path.join(self.path, file))]
        return filenames
    
    def file_paths(self) -> List[str]:
        filenames = [os.path.join(self.path, file) for file in os.listdir(self.path) if os.path.isfile(os.path.join(self.path, file))]
        return filenames
    
    # Contained Dirs
    def dirs(self) -> List["DIR"]:
        dirs = []
        for dir_name in os.listdir(self.path): 
            dir_path = os.path.join(self.path, dir_name)
            if os.path.isdir(dir_path):
                dirs.append( DIR(dir_path) )
        return dirs        
    
    def dir_names(self) -> List[str]:
        dir_names = [element for element in os.listdir(self.path) if os.path.isdir(os.path.join(self.path, element))]
        return dir_names

    def dir_paths(self) -> List[str]:
        dir_paths = [os.path.join(self.path, element) for element in os.listdir(self.path) if os.path.isdir(os.path.join(self.path, element))]
        return dir_paths
    
    # Struct
    def map(self) -> Dict[str, Any]:
        dir_tree={}
        
        file_names = self.file_names()
        for name in file_names:
            dir_tree[name] = os.path.join(self.path, name)

        dirs = self.dirs()        
        for dir in dirs:
            dir_tree[dir.name] = dir.map()
            
        return dir_tree
        
        
                
    