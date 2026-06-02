class TranscriptBuffer:
    def __init__(self) -> None:
        self.lines: list[str] = []

    def add_system(self, text: str) -> str:
        line = f"Receptionist: {text}"
        self.lines.append(line)
        return line

    def add_caller(self, text: str) -> str:
        line = f"Caller: {text}"
        self.lines.append(line)
        return line

    def text(self) -> str:
        return "\n".join(self.lines)
