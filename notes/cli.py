import typer
from datetime import datetime
from notes.storage import add_note, get_notes, delete_note, search_notes, edit_note

app = typer.Typer(help="A simple CLI note-taking app.")


@app.callback()
def callback():
    pass


def _format_note(note: dict) -> str:
    date = datetime.fromisoformat(note["created_at"]).strftime("%Y-%m-%d %H:%M")
    note_id = typer.style(f"[{note['id']}]", fg=typer.colors.CYAN, bold=True)
    content = note["content"]
    timestamp = typer.style(f"({date})", fg=typer.colors.BRIGHT_BLACK)
    return f"{note_id} {content}  {timestamp}"


@app.command()
def add(content: str = typer.Argument(..., help="The note content")):
    """Add a new note."""
    note = add_note(content)
    msg = typer.style(f"Note #{note['id']} saved.", fg=typer.colors.GREEN)
    typer.echo(msg)


@app.command()
def list():
    """List all notes."""
    notes = get_notes()
    if not notes:
        typer.echo(typer.style("No notes yet. Use 'notes add' to create one.", fg=typer.colors.YELLOW))
        return
    for note in notes:
        typer.echo(_format_note(note))


@app.command()
def edit(
    note_id: int = typer.Argument(..., help="ID of the note to edit"),
    content: str = typer.Argument(..., help="New content for the note"),
):
    """Edit an existing note by ID."""
    if edit_note(note_id, content):
        msg = typer.style(f"Note #{note_id} updated.", fg=typer.colors.GREEN)
        typer.echo(msg)
    else:
        typer.echo(typer.style(f"No note found with ID {note_id}.", fg=typer.colors.RED), err=True)
        raise typer.Exit(code=1)


@app.command()
def search(query: str = typer.Argument(..., help="Keyword to search for")):
    """Search notes by keyword."""
    results = search_notes(query)
    if not results:
        typer.echo(typer.style(f"No notes matching '{query}'.", fg=typer.colors.YELLOW))
        return
    for note in results:
        typer.echo(_format_note(note))


@app.command()
def delete(note_id: int = typer.Argument(..., help="ID of the note to delete")):
    """Delete a note by ID."""
    if delete_note(note_id):
        msg = typer.style(f"Note #{note_id} deleted.", fg=typer.colors.RED)
        typer.echo(msg)
    else:
        typer.echo(typer.style(f"No note found with ID {note_id}.", fg=typer.colors.RED), err=True)
        raise typer.Exit(code=1)


def main():
    app()
