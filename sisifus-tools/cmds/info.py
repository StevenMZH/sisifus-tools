import click
from sisifus_tools import __version__
from sisifus_tools.pkg_manager.installer import PackageManager
from sisifus_tools.pkg_manager.package import WorkspacePackage
from sisifus_tools.internal.messages import title_message

# Lists    
@click.command("version")
def version():
    """sisifus_tools-builder version"""
    title_message(f"sisifus-tools, version {__version__}")

