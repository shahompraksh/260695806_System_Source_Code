from authentication import Authentication
from file_manager import FileManager
from menu import Menu
from playlist_manager import PlaylistManager


def main():
    """Build the application services, restore saved data, and start the UI.

    Playlists are read from ``playlists.txt`` before the interactive menu
    begins, so any saved data is available during the session.
    """
    manager = PlaylistManager()
    files = FileManager()

    # Restore playlists from disk so they are available in the menu.
    manager.playlists.extend(files.import_playlist("playlists.txt"))
    Menu(Authentication(), manager, files).run()


if __name__ == "__main__":
    main()
