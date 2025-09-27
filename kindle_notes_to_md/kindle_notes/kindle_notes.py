import re

def normalize(text):
    text = re.sub(r"[\u200b\uFEFF]", "", text) 
    return text.strip().lower()

class Notes:
    def __init__(self, file: str):
        with open(file, encoding="utf-8-sig") as f:
            self._lines = [l.strip() for l in f if l.strip()]
        self.books = self.ExtractBookList()

    def ExtractBookList(self):
        books = []
        actual_book = None
        for line in self._lines:
            if "==========" in line:
                actual_book = None
            elif actual_book is None:
                actual_book = re.sub(r"\([^)]*\)|\[[^]]*\]", "", line).strip()
                books.append(actual_book)
        return {b for b in books}

class Book(Notes):
    def __init__(self, file: str, title: str):
        super().__init__(file)
        # Buscamos título normalizado
        matched = None
        for b in self.books:
            if normalize(b) == normalize(title):
                matched = b
                break
        if not matched:
            raise Exception(f"Book '{title}' not found")
        self.title = matched
        self.clippings = self.ExtractBookClippings()
        self.clippings = self._remove_consecutive_duplicates(self.clippings)

    def ExtractBookClippings(self):
        clippings = []
        capturing = False
        current_entry = None

        for line in self._lines:
            if "==========" in line:
                capturing = False
                current_entry = None
            elif not capturing and normalize(re.sub(r"\([^)]*\)|\[[^]]*\]", "", line)) == normalize(self.title):
                capturing = True
            elif capturing:
                if line.startswith("-"):
                    if re.search(r"highlight|resaltado|subrayado|surlignage", line, re.I):
                        pos_match = re.search(r"posición (\d+)-(\d+)", line)
                        if pos_match:
                            start, end = int(pos_match.group(1)), int(pos_match.group(2))
                        else:
                            start, end = None, None
                        current_entry = {"text": "", "position": (start, end), "notes": []}
                        clippings.append(current_entry)
                    elif re.search(r"note|nota|anotación|annotation", line, re.I):
                        pos_match = re.search(r"posición (\d+)", line)
                        if pos_match:
                            pos = int(pos_match.group(1))
                        else:
                            pos = None
                        for entry in reversed(clippings):
                            if entry["position"] is not None and entry["position"][0] <= pos <= entry["position"][1]:
                                current_entry = entry
                                break
                        else:
                            current_entry = None
                else:
                    if current_entry:
                        if current_entry["text"] == "":
                            current_entry["text"] = line
                        else:
                            current_entry["notes"].append(line)
        return clippings

    def _remove_consecutive_duplicates(self, clippings):
        if not clippings:
            return []
        cleaned = []
        prev_text = None
        for clip in clippings:
            text = clip["text"].strip()
            if text == prev_text:
                cleaned[-1] = clip
            else:
                cleaned.append(clip)
            prev_text = text
        return cleaned
