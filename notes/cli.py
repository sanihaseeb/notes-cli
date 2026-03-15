import typer
from notes.storage import add_note

app = typer.Typer(help="A simple CLI note-taking app.")


@app.callback()
def callback():
    pass


@app.command()
def add(content: str = typer.Argument(..., help="The note content")):
    """Add a new note."""
    note = add_note(content)
    typer.echo(f"Note #{note['id']} saved.")


def main():
    app()
