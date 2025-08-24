from dataclasses import dataclass
from typing import Optional

@dataclass
class Paper:
    """A class to store paper information."""
    name: str                # Name/title of the paper
    location: str            # Filesystem path to the paper
    summary: Optional[str] = None  # Optional summary of the paper

    def __str__(self) -> str:
        """Return a string representation of the Paper."""
        summary_preview = f"{self.summary[:50]}..." if self.summary else "No summary available"
        return (
            f"Paper: {self.name}\n"
            f"Location: {self.location}\n"
            f"Summary: {summary_preview}\n"
        )