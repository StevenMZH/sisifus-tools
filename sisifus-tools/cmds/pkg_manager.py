import click
from temple.pkg_manager.tester import test_package
from temple.pkg_manager.installer import PackageManager
from temple import official_packages_url

# Package Manager (Installer) 

@click.command("install")
@click.argument("path")
@click.argument("repo", required=False)
def install(path: str, repo: str = None):
    """Install workspace builds/interpreters/modules."""
    if repo is None:
        from temple import official_packages_url
        repo = official_packages_url
    PackageManager().install(path, repo)

@click.command("uninstall")
@click.argument("package")
def uninstall(package:str):
    PackageManager().uninstall(package)

@click.command("update")
@click.argument("package")
def update(package:str):
    PackageManager().update(package)

@click.command("search-updates")
def search_updates():
    PackageManager().search_updates()


# Package Tester

@click.command("test-mypackage")
@click.argument("package_name")
def test_mypackage(package_name: str):
    test_package(package_name)


# Save/Load User Workspace-Templates

@click.command("export-mypackage")
@click.argument("workspace")
def export_mypackage(workspace: str):
    pass


@click.command("cmd")
@click.argument("workspace")
@click.argument("cmd")
def cmd(workspace: str, cmd: str):
    """
    Run a setup command in the specified workspace.
    """
    pass

