"""Define a named collection of songs and its editing operations."""

import random
from song import Song


class Playlist:
    """Store a playlist name and the songs it contains, in display order.

    The ``songs`` attribute is a list of Song objects. Song title matching in
    update, removal, and duplicate checks ignores differences in letter case.
    """

    def __init__(self, name):
        """Set the playlist name and initialize its song list as empty.

        Args:
            name: Text used as the playlist's display name.
        """
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add one Song object to the end of the playlist.

        Args:
            song: Song instance to append.

        Returns:
            True after the song is added.

        Raises:
            TypeError: If ``song`` is not a Song instance.
        """
        if not isinstance(song, Song):
            raise TypeError("Only Song objects can be added.")

        self.songs.append(song)
        return True

    def update_song(self, old_name, new_name, new_singer, new_genre):
        """Change the details of the first song matching ``old_name``.

        The title comparison ignores letter case. The first match receives
        all three new values; later songs with the same title are unchanged.

        Returns True if a matching song was updated, otherwise False.
        """
        for song in self.songs:
            if song.name.casefold() == old_name.casefold():
                song.update_details(new_name, new_singer, new_genre)
                return True

        return False

    def remove_song(self, song_name):
        """Delete the first song whose title matches ``song_name``.

        Letter case is ignored when comparing titles. Return True if a song
        was removed, or False if the playlist contains no matching title.
        """
        for song in self.songs:
            if song.name.casefold() == song_name.casefold():
                self.songs.remove(song)
                return True

        return False

    def display_songs(self):
        """Return a separate list containing the same Song objects.

        Changing the returned list does not change the playlist's list, but
        the Song objects inside it are shared with the playlist.
        """
        return list(self.songs)

    def find_duplicates(self):
        """Return songs whose title appeared earlier in this playlist.

        Title matching ignores letter case; the first occurrence is excluded.
        """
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
        """Sort the stored list alphabetically by title, ignoring case.

        This changes the order of ``self.songs`` directly and returns nothing.
        """
        self.songs.sort(key=lambda song: song.name.casefold())

    def shuffle_songs(self):
        """Randomly rearrange ``self.songs`` in place.

        The same songs remain in the playlist; only their order changes.
        """
        random.shuffle(self.songs)
