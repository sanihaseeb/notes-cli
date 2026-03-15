import typer
from datetime import datetime
from notes.storage import add_note, get_notes, delete_note, search_notes, edit_note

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


@app.command()
def edit(
    note_id: int = typer.Argument(..., help="ID of the note to edit"),
    content: str = typer.Argument(..., help="New content for the note"),
):
    """Edit an existing note by ID."""
    if edit_note(note_id, content):
        typer.echo(f"Note #{note_id} updated.")
    else:
        typer.echo(f"No note found with ID {note_id}.", err=True)
        raise typer.Exit(code=1)


@app.command()
def search(query: str = typer.Argument(..., help="Keyword to search for")):
    """Search notes by keyword."""
    results = search_notes(query)
    if not results:
        typer.echo(f"No notes matching '{query}'.")
        return
    for note in results:
        date = datetime.fromisoformat(note["created_at"]).strftime("%Y-%m-%d %H:%M")
        typer.echo(f"[{note['id']}] {note['content']}  ({date})")


@app.command()
def delete(note_id: int = typer.Argument(..., help="ID of the note to delete")):
    """Delete a note by ID."""
    if delete_note(note_id):
        typer.echo(f"Note #{note_id} deleted.")
    else:
        typer.echo(f"No note found with ID {note_id}.", err=True)
        raise typer.Exit(code=1)


def main():
    app()
