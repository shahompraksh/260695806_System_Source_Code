"""Store songs in a playlist."""

import random
from song import Song


class Playlist:
    """A named collection of songs."""

    def __init__(self, name):
        """Create an empty playlist."""
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add a Song to the playlist."""
        if not isinstance(song, Song):
            raise TypeError("Only Song objects can be added.")

        self.songs.append(song)
        return True

    def update_song(self, old_name, new_name, new_singer, new_genre):
        """Update the first song with this title, ignoring case."""
        for song in self.songs:
            if song.name.casefold() == old_name.casefold():
                song.update_details(new_name, new_singer, new_genre)
                return True

        return False

    def remove_song(self, song_name):
        """Remove the first song with this title, ignoring case."""
        for song in self.songs:
            if song.name.casefold() == song_name.casefold():
                self.songs.remove(song)
                return True

        return False

    def display_songs(self):
        """Return a shallow copy of the playlist's song list."""
        return list(self.songs)

    def find_duplicates(self):
        """Return repeated song entries, leaving out each first occurrence."""
        seen = set()
        duplicates = []

        for song in self.songs:
            song_name = song.name.casefold()

            if song_name in seen:
                duplicates.append(song)
            else:
                seen.add(song_name)

        return duplicates

    def sort_songs(self):
        """Sort the song list alphabetically by title, ignoring case."""
        self.songs.sort(key=lambda song: song.name.casefold())

    def shuffle_songs(self):
        """Randomly rearrange the existing song list in place."""
        random.shuffle(self.songs)
