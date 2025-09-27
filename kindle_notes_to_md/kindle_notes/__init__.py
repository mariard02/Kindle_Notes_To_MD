from .kindle_notes import Book, Notes  

def format_annotations(book: Book) -> str:
    md_text = f"# {book.title}\n\n"
    for clip in book.clippings:
        md_text += f"*{clip['text']}*\n\n"
        if clip.get("notes"):
            for note in clip["notes"]:
                md_text += f"{note}\n\n"
        md_text += "---\n\n"  # divisor entre anotaciones
    return md_text
