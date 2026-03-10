import os
import sys

__version__ = "0.1.0"

if sys.platform.startswith("win"):
    workspaces_packages = r"C:\.temple\workspaces"
    servers_path = r"C:\.temple\servers"
else:
    workspaces_packages = os.path.join(os.path.expanduser("~"), ".temple", "workspaces")
    servers_path = os.path.join(os.path.expanduser("~"), ".temple", "servers")
    
official_packages_url = "https://github.com/StevenMZH/Temple-Packages.git"

# Search root
def project_root() -> str | None:
    """
    """
    current_dir = os.getcwd()
    while True:
        temple_path = os.path.join(current_dir, "temple.yml")
        if os.path.isfile(temple_path):
            return current_dir
        parent_dir = os.path.dirname(current_dir)
        if parent_dir == current_dir:
            # Llegó a la raíz del sistema y no encontró temple.yml
            return "."
        current_dir = parent_dir

PROJECT_ROOT = project_root()
if PROJECT_ROOT:
    os.chdir(PROJECT_ROOT)
    
