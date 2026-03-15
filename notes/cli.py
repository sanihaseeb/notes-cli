import typer
from datetime import datetime
from notes.storage import add_note, get_notes

app = typer.Typer(help="A simple CLI note-taking app.")


@app.callback()
def callback():
    pass


@app.command()
def add(content: str = typer.Argument(..., help="The note content")):
    """Add a new note."""
    note = add_note(content)
    typer.echo(f"Note #{note['id']} saved.")


@app.command()
def list():
    """List all notes."""
    notes = get_notes()
    if not notes:
        typer.echo("No notes yet. Use 'notes add' to create one.")
        return
    for note in notes:
        date = datetime.fromisoformat(note["created_at"]).strftime("%Y-%m-%d %H:%M")
        typer.echo(f"[{note['id']}] {note['content']}  ({date})")


def main():
    app()
