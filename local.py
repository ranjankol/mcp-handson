from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("LocalNotes")

@mcp.tool()
def add_note_to_file(content: str) -> str:
    """Reads and returns the contents of the user's local notes. 
    Args:
        content (str): The text content to be append.
    """
    filename = Path(__file__).resolve().parent /"notes.txt"

    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(content + "\n")
        return f"Content append to {filename}"
    except Exception as e:
        return f"Error appebd to file {filename}: {e}"

@mcp.tool()
def read_notes_from_file() -> str:
    """
        Read and return the content of the local notes.
    Returns:
        content: Unused parameter, kept for compatibility with the tool interface.
    """
    filename =  Path(__file__).resolve().parent /"notes.txt"

    try:
        with open(filename, "r", encoding="utf-8") as f:
            notes = f.read()
        return notes if notes else "No notes found."
    except FileNotFoundError:
        return "No notes file found."
    except Exception as e:
        return f"Error reading file {filename}: {e}"



if __name__ == "__main__":
    mcp.run("stdio")