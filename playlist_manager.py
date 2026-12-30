"""Create, look up, rename, remove, and organize application playlists."""

from playlist import Playlist


class PlaylistManager:
    """Own and organize the playlists available during an application run.

    Playlist names are compared after trimming surrounding whitespace and
    ignoring letter case. The ``playlists`` attribute contains Playlist
    objects in the order used by the application.
    """

    def __init__(self):
        """Create an empty list that will hold Playlist objects."""
        self.playlists = []

    def create_playlist(self, name):
        """Create and store a playlist if ``name`` is valid and unused.

        Leading and trailing spaces are removed before saving. Names that
        differ only by letter case count as the same name. Return True when
        the playlist is created; otherwise return False.
        """
        if not isinstance(name, str):
            return False

        name = name.strip()
        if not name or self.get_playlist(name) is not None:
            return False

        self.playlists.append(Playlist(name))
        return True

    def get_playlist(self, name):
        """Return the playlist matching ``name``, or None if no match exists.

        Surrounding spaces are ignored and matching is case-insensitive.
        Non-string and blank names are treated as having no match.
        """
        if not isinstance(name, str) or not name.strip():
            return None

        name = name.strip()
        for playlist in self.playlists:
            if playlist.name.casefold() == name.casefold():
                return playlist

        return None

    def rename_playlist(self, old_name, new_name):
        """Rename a playlist when the new trimmed name is available.

        Return False if either name is invalid, the old playlist is missing,
        or another playlist already uses the new name.
        """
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
        """Remove the playlist matching ``name`` from the collection.

        Return True when a playlist was found and removed. Return False when
        no playlist has the supplied name.
        """
        playlist = self.get_playlist(name)

        if playlist is None:
            return False

        self.playlists.remove(playlist)
        return True

    def sort_playlists(self):
        """Reorder the stored playlist list alphabetically by playlist name.

        Letter case does not affect ordering. The existing list is sorted in
        place, so its new order is visible to the rest of the application.
        """
        self.playlists.sort(
            key=lambda playlist: playlist.name.casefold()
        )

    def find_duplicate_songs(self):
        """Map each repeated title to the playlists that contain it.

        Title matching ignores letter case, and each playlist name appears
        only once in the result for a given title.
        """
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

        for details in song_occurrences.values():
            playlist_names = list(dict.fromkeys(details["playlists"]))
            if len(playlist_names) > 1:
                duplicates[details["song_name"]] = playlist_names

        return duplicates

    def display_playlists(self):
        """Return a separate list containing the same Playlist objects.

        Editing the returned list does not change ``self.playlists``. The
        Playlist objects themselves are shared between both lists.
        """
        return list(self.playlists)
