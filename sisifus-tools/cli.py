import click
from temple import __version__

from sisifus_tools.cmds.info import version, list, about
from sisifus_tools.cmds.pkg_manager import install, uninstall, update, search_updates, cmd, test_mypackage
from sisifus_tools.cmds.workspace import init, add_workspace, module, build, walk_thought
from sisifus_tools.cmds.ai_agent import prompt, virtualize
from sisifus_tools.internal.messages import error_message, warning_message, info_message, success_message
from sisifus_tools.cmds.servers import servers, load_server, save_server, remove_server, deploy

@click.group()
@click.version_option(__version__, prog_name="temple-builder")
def cli():
    """Temple - Builder Fullstack CLI"""
    pass

# Info commands
cli.add_command(version)

#
cli.add_command("map")

def main():
    cli()

if __name__ == "__main__":
    try:
        cli()
    except Exception as e:
        error_message(f"\n\n{e}", error_type="Unexpected Error")
