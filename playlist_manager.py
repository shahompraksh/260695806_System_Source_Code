"""Manage the playlists in the application."""

from playlist import Playlist


class PlaylistManager:
    """Create, find, and organize playlists."""

    def __init__(self):
        """Start with no playlists."""
        self.playlists = []

    def create_playlist(self, name):
        """Create a playlist if its name is non-empty and unused."""
        if not isinstance(name, str):
            return False

        name = name.strip()
        if not name or self.get_playlist(name) is not None:
            return False

        self.playlists.append(Playlist(name))
        return True

    def get_playlist(self, name):
        """Find a playlist by name, ignoring case and surrounding spaces."""
        if not isinstance(name, str) or not name.strip():
            return None

        name = name.strip()
        for playlist in self.playlists:
            if playlist.name.casefold() == name.casefold():
                return playlist

        return None

    def rename_playlist(self, old_name, new_name):
        """Rename a playlist if the new name is available."""
        playlist = self.get_playlist(old_name)

        if not isinstance(new_name, str):
            return False

        new_name = new_name.strip()
        if not new_name:
            return False

        existing_playlist = self.get_playlist(new_name)
        if playlist is None or (
            existing_playlist is not None and existing_playlist is not playlist
        ):
            return False

        playlist.name = new_name
        return True

    def remove_playlist(self, name):
        """Remove a playlist by name."""
        playlist = self.get_playlist(name)

        if playlist is None:
            return False

        self.playlists.remove(playlist)
        return True

    def sort_playlists(self):
        """Sort the playlist collection by name, ignoring letter case."""
        self.playlists.sort(
            key=lambda playlist: playlist.name.casefold()
        )

    def find_duplicate_songs(self):
        """Return song titles that appear in more than one playlist."""
        song_occurrences = {}

        for playlist in self.playlists:
            for song in playlist.songs:
                song_key = song.name.casefold()

                if song_key not in song_occurrences:
                    song_occurrences[song_key] = {
                        "song_name": song.name,
                        "playlists": []
                    }

                song_occurrences[song_key]["playlists"].append(
                    playlist.name
                )

        duplicates = {}

        for song_key, details in song_occurrences.items():
            playlist_names = list(dict.fromkeys(details["playlists"]))
            if len(playlist_names) > 1:
                duplicates[details["song_name"]] = playlist_names

        return duplicates

    def display_playlists(self):
        """Return a shallow copy of the manager's playlist list."""
        return list(self.playlists)
