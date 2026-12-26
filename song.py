"""Represent a song in a playlist."""


class Song:
    """Keep a song's title, singer, and genre."""

    def __init__(self, name, singer, genre):
        """Set the song details."""
        self.name = name
        self.singer = singer
        self.genre = genre

    def update_details(self, name, singer, genre):
        """Update the song details."""
        self.name = name
        self.singer = singer
        self.genre = genre

    def __str__(self):
        """Format the song details for display."""
        return (
            f"Song: {self.name} | "
            f"Singer: {self.singer} | "
            f"Genre: {self.genre}"
        )
