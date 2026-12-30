"""Save playlists to and restore them from the application's text format."""

from song import Song
from playlist import Playlist


class FileManager:
    """Convert between Playlist objects and the application's text format.

    Export writes each playlist and its songs as labeled lines. Import reads
    that same format and rebuilds Playlist and Song objects.
    """

    def export_playlists(self, playlists, filename="playlists.txt"):
        """Write playlist names and song details to a text file.

        Each playlist begins with ``Playlist:`` followed by its name. Song
        rows contain the title, singer, and genre separated by vertical bars.
        Empty playlists receive a descriptive marker line.

        Args:
            playlists: Iterable of Playlist objects to save.
            filename: Destination path. Defaults to ``playlists.txt``.

        Returns:
            True if writing finishes successfully; False if an operating
            system error prevents the file from being written.
        """

        try:
            with open(filename, "w", encoding="utf-8") as file:
                for playlist in playlists:
                    file.write(f"Playlist: {playlist.name}\n")

                    if not playlist.songs:
                        file.write("No songs in this playlist.\n")
                    else:
                        for song in playlist.songs:
                            file.write(
                                f"Song: {song.name} | "
                                f"Singer: {song.singer} | "
                                f"Genre: {song.genre}\n"
                            )

                    file.write("\n")

            print(f"Playlists exported successfully to {filename}.")
            return True

        except OSError as error:
            print(f"Export failed: {error}")
            return False

    def import_playlist(self, filename):
        """Build playlists from the application's text file format.

        Playlist header lines start new playlists. Song lines are added to
        the most recently declared playlist. Blank lines and empty-playlist
        marker lines are ignored.

        Args:
            filename: Path to the text file to read.

        Returns:
            A list of Playlist objects. If the file cannot be opened or a
            song row does not have the expected three fields, return an empty
            list and print the error.
        """

        playlists = []
        current_playlist = None

        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()

                    if not line or line == "No songs in this playlist.":
                        continue

                    if line.startswith("Playlist: "):
                        playlist_name = line[len("Playlist: "):]
                        current_playlist = Playlist(playlist_name)
                        playlists.append(current_playlist)

                    elif line.startswith("Song: ") and current_playlist:
                        details = line[len("Song: "):].split(" | ")

                        if (
                            len(details) != 3
                            or not details[1].startswith("Singer: ")
                            or not details[2].startswith("Genre: ")
                        ):
                            raise ValueError("Invalid song format.")

                        song_name = details[0].strip()
                        singer = details[1].removeprefix("Singer: ").strip()
                        genre = details[2].removeprefix("Genre: ").strip()

                        current_playlist.add_song(
                            Song(song_name, singer, genre)
                        )

            print(f"Imported {len(playlists)} playlist(s) successfully.")
            return playlists

        except (OSError, ValueError) as error:
            print(f"Import failed: {error}")
            return []

