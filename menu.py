from song import Song


class Menu:
    """Coordinate user input and call the playlist application's services.

    The menu receives authentication, playlist management, and file handling
    objects so each user action can use the relevant part of the application.
    """

    def __init__(self, auth, manager, files):
        """Store the services needed to handle menu actions.

        Args:
            auth: Object that checks credentials and reports lockout state.
            manager: Object that stores and organizes playlists.
            files: Object that imports and exports playlist data.
        """
        self.auth = auth
        self.manager = manager
        self.files = files

    def run(self):
        """Require login, then repeatedly display and handle menu choices.

        Choice 14 exits the application. Invalid input prints an error and
        returns to the menu. If login fails because the account is locked,
        the method returns without showing the playlist menu.
        """
        if not self._login():
            return

        actions = [
            self._create, self._view, self._add_song, self._update_song,
            self._remove_song, self._sort_songs, self._shuffle_songs,
            self._sort_playlists, self._duplicates, self._rename,
            self._delete, self._export, self._import,
        ]
        while True:
            self._show_menu()
            choice = input("Choose 1-14: ").strip()
            if choice == "14":
                print("Thank you for using Music Playlist Sorter!")
                return
            if choice.isdigit() and 1 <= int(choice) <= len(actions):
                actions[int(choice) - 1]()
            else:
                print("Invalid choice. Please select 1-14.")

    def _login(self):
        """Prompt for credentials until login succeeds or a lockout begins.

        Return True after successful authentication and False once the
        authentication service reports an active lockout.
        """
        print("\nMUSIC PLAYLIST SORTER")
        while True:
            if self.auth.authenticate(input("Username: "), input("Password: ")):
                return True
            if self.auth.locked_until is not None:
                return False

    def _show_menu(self):
        """Print the numbered actions available to the user."""
        print("\n1 Create playlist   2 View playlists   3 Add song")
        print("4 Update song       5 Remove song     6 Sort songs")
        print("7 Shuffle songs     8 Sort playlists  9 Find duplicates")
        print("10 Rename playlist  11 Delete playlist 12 Export")
        print("13 Import           14 Exit")

    def _playlist(self):
        """Ask for a playlist name and return the matching playlist.

        The manager handles case-insensitive name matching. If it finds no
        match, print a message and return None.
        """
        playlist = self.manager.get_playlist(input("Playlist name: "))
        if playlist is None:
            print("Playlist not found.")
        return playlist

    def _create(self):
        """Prompt for a name and report whether a playlist was created."""
        name = input("Playlist name: ")
        message = "Playlist created." if self.manager.create_playlist(name) else "Name is empty or already used."
        print(message)

    def _view(self):
        """Print every playlist and its songs, or report an empty collection."""
        if not self.manager.playlists:
            print("No playlists available.")
        for playlist in self.manager.playlists:
            print(f"\n{playlist.name}")
            for song in playlist.display_songs():
                print(song)

    def _add_song(self):
        """Collect song details and append the new song to a chosen playlist."""
        playlist = self._playlist()
        if playlist:
            playlist.add_song(Song(input("Song: "), input("Singer: "), input("Genre: ")))
            print("Song added.")

    def _update_song(self):
        """Replace a song's title, singer, and genre in a chosen playlist."""
        playlist = self._playlist()
        if playlist:
            result = playlist.update_song(
                input("Current song: "), input("New song: "),
                input("Singer: "), input("Genre: "),
            )
            print("Song updated." if result else "Song not found.")

    def _remove_song(self):
        """Remove a named song from a chosen playlist and report the result."""
        playlist = self._playlist()
        if playlist:
            result = playlist.remove_song(input("Song to remove: "))
            print("Song removed." if result else "Song not found.")

    def _sort_songs(self):
        """Sort the songs in a playlist selected by the user."""
        self._change_songs("sort_songs", "Songs sorted.")

    def _shuffle_songs(self):
        """Randomize the order of songs in a playlist selected by the user."""
        self._change_songs("shuffle_songs", "Songs shuffled.")

    def _change_songs(self, method, message):
        """Run a named song-ordering method on a selected playlist.

        Args:
            method: Name of a no-argument method on the Playlist object.
            message: Confirmation text printed after the method runs.
        """
        playlist = self._playlist()
        if playlist:
            getattr(playlist, method)()
            print(message)

    def _sort_playlists(self):
        """Sort all playlists by name and confirm the action."""
        self.manager.sort_playlists()
        print("Playlists sorted.")

    def _duplicates(self):
        """Print song titles found across multiple playlists and their names."""
        duplicates = self.manager.find_duplicate_songs()
        if not duplicates:
            print("No duplicate songs found.")
        for song, playlists in duplicates.items():
            print(f"{song}: {', '.join(playlists)}")

    def _rename(self):
        """Prompt for old and new playlist names, then report the result."""
        old = input("Current playlist name: ")
        new = input("New playlist name: ")
        result = self.manager.rename_playlist(old, new)
        print("Playlist renamed." if result else "Unable to rename playlist.")

    def _delete(self):
        """Prompt for a playlist name, remove it, and report the result."""
        result = self.manager.remove_playlist(input("Playlist to delete: "))
        print("Playlist deleted." if result else "Playlist not found.")

    def _export(self):
        """Write all current playlists to the default playlist file."""
        self.files.export_playlists(self.manager.playlists)

    def _import(self):
        """Load playlists from disk and add only names not already present.

        Existing playlists are kept when an imported playlist has a matching
        name. Playlist-name matching follows the manager's case-insensitive
        lookup rules.
        """
        imported = self.files.import_playlist("playlists.txt")
        for playlist in imported:
            if self.manager.get_playlist(playlist.name) is None:
                self.manager.playlists.append(playlist)
        print("Playlists imported.")
