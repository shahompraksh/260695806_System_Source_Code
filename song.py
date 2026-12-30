"""Define the data and display format for one song."""


class Song:
    """Store the three text fields shown for a song in the application.

    Attributes:
        name: The song title.
        singer: The singer or artist name.
        genre: The song's genre.
    """

    def __init__(self, name, singer, genre):
        """Create a song and assign its title, singer, and genre fields.

        Args:
            name: Song title to store.
            singer: Singer or artist to store.
            genre: Genre to store.
        """
        self.name = name
        self.singer = singer
        self.genre = genre

    def update_details(self, name, singer, genre):
        """Replace all three stored song fields with the supplied values.

        Args:
            name: New song title.
            singer: New singer or artist name.
            genre: New genre.
        """
        self.name = name
        self.singer = singer
        self.genre = genre

    def __str__(self):
        """Return the song details as a readable single-line string."""
        return (
            f"Song: {self.name} | "
            f"Singer: {self.singer} | "
            f"Genre: {self.genre}"
        )
