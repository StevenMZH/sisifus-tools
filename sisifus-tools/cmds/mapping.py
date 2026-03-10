import click


@click.command("map")
@click.argument("path", required=False)
@click.option('--save', is_flag=True, help="Sava file tree mapped data")
def map_filesys():
    pass

