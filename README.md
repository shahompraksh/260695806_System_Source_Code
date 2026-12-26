# CET3016 Music Playlist Sorter

**Student:** Deepika Kafle

**Student ID:** 260695806

**Module:** CET3016 Enterprise Software Engineering

## Overview

Music Playlist Sorter is a command-line Python program for organizing songs
into named playlists. It has a login prompt and a numbered menu for managing
playlists and their songs. Playlist data is kept in memory while the program
runs. The user can save it to, or load it from, the plain-text file
`playlists.txt`.

The program is split into small classes so that each part has a clear job. A
`Song` holds the details for one track, a `Playlist` groups songs together,
and a `PlaylistManager` works with the full set of playlists. Authentication
and file storage are handled separately. `main.py` ties those parts together
and handles the prompts shown in the terminal.

## Features

- Login with a fixed username and password.
- Lock login for five minutes after three incorrect attempts.
- Create, view, rename, sort, and delete playlists.
- Add songs with a title, singer, and genre; edit or remove songs later.
- Sort songs alphabetically or shuffle their order.
- Find song titles that appear in more than one playlist.
- Import and export playlist data using a text file.

## Project files

```text
.
├── authentication.py       # Login checks and lockout timer
├── file_manager.py         # Reads and writes playlist text files
├── main.py                 # Login prompt and application menu
├── playlist.py             # Operations on songs in one playlist
├── playlist_manager.py     # Operations across playlists
├── playlists.txt           # Playlist data loaded by the app
├── song.py                 # Song details and display format
└── tests/
    ├── test_authentication.py
    ├── test_file_manager.py
    └── test_playlist.py
```

## How the code is organized

The files work together in a simple flow. `main.py` creates the application
objects, imports saved playlists, and handles the user's choices. When the
user asks to add a song, for example, `main.py` reads the entered values,
creates a `Song`, finds the requested `Playlist` through the manager, and asks
that playlist to store the song. The classes keep the actual data operations
out of the menu code.

### `Song`

The `Song` class in `song.py` stores three pieces of information: `name`,
`singer`, and `genre`. `update_details()` replaces those values, and printing a
song displays them on one line.

The class does not decide whether a title is unique or whether a field is
blank. It simply stores what it receives. Validation of playlist names is
handled by the manager, while song details are entered directly at the menu.

### `Playlist`

The `Playlist` class in `playlist.py` has a name and a list of `Song` objects.
It can add a song, update or remove the first song matching a title, return a
copy of its song list for display, find repeated titles within that playlist,
sort songs by title, and shuffle them. Title matching and sorting ignore
capitalization. `add_song()` only accepts a `Song` object.

Song updates and removals affect the first matching title in the playlist. If
the same title was added more than once, later copies remain in the list. The
playlist's `find_duplicates()` method can return repeated entries inside one
playlist, although the menu's duplicate search uses the manager method to
compare titles across different playlists.

### `PlaylistManager`

The `PlaylistManager` class in `playlist_manager.py` keeps the collection of
playlists. It creates playlists with non-empty, unique names, finds playlists,
renames or removes them, and sorts them by name. Playlist-name lookups ignore
capitalization and spaces at the start or end. Its duplicate-song search
reports a title only when it appears in at least two different playlists;
multiple copies in just one playlist do not count.

The manager also returns a copy of its playlist list for display. Playlist
objects in that copy are the same objects held by the manager, so changing a
playlist still changes the data managed by the application.

### `Authentication`

The `Authentication` class in `authentication.py` checks the entered details
against the username and password set in the class. It tracks failed attempts
and starts a 300-second lockout after the third failure. During the lockout,
even correct details are rejected. The counter resets after the lockout ends
or a successful login.

The timer uses Python's monotonic clock, which is meant for measuring elapsed
time. The program keeps login state only while it is running; restarting the
application starts the failed-attempt counter over.

### `FileManager`

The `FileManager` class in `file_manager.py` writes playlists to a text file
and rebuilds playlist and song objects when importing. Export replaces the
destination file. If a file operation fails, the method prints an error and
returns `False` for export or an empty list for import.

The import method reads the file from top to bottom. A playlist header starts
a new playlist, and following song rows are added to it until another header
appears. Blank lines and the empty-playlist marker are skipped because the
playlist object already represents an empty playlist when it has no songs.

### `main.py`

`main.py` connects these classes. At startup it reads `playlists.txt`, asks the
user to log in, and then displays the menu. The menu choices call the relevant
playlist or file-manager methods. Choosing **Exit** ends the program.

The menu runs in a loop, so a completed action returns to the list of choices.
If a requested playlist or song cannot be found, the program prints a message
and returns to the menu. Input is collected with Python's `input()` function,
so the app expects to be run in a terminal.

The main startup sequence is:

1. Create an `Authentication`, `PlaylistManager`, and `FileManager` object.
2. Read `playlists.txt` and add the returned playlists to the manager.
3. Keep asking for login details until authentication succeeds.
4. Show the menu and call a method for each selected action.
5. Stop the loop when the user chooses option 14.

This is why saved playlists are available immediately after login, while
changes made during the session stay in memory until export.

### Main methods at a glance

| Class | Method | Purpose |
| --- | --- | --- |
| `Song` | `update_details(name, singer, genre)` | Replace all three song fields. |
| `Playlist` | `add_song(song)` | Add a `Song` object to the playlist. |
| `Playlist` | `update_song(old_name, new_name, new_singer, new_genre)` | Update the first matching title. |
| `Playlist` | `remove_song(song_name)` | Remove the first matching title. |
| `Playlist` | `sort_songs()` / `shuffle_songs()` | Change the order of songs. |
| `PlaylistManager` | `create_playlist(name)` | Create a playlist when its name is available. |
| `PlaylistManager` | `get_playlist(name)` | Find a playlist by name. |
| `PlaylistManager` | `rename_playlist(old_name, new_name)` | Change an existing playlist's name. |
| `PlaylistManager` | `remove_playlist(name)` | Remove a playlist from the collection. |
| `PlaylistManager` | `find_duplicate_songs()` | Find titles shared across playlists. |
| `FileManager` | `export_playlists(playlists, filename)` | Write playlist data to a text file. |
| `FileManager` | `import_playlist(filename)` | Read playlist data and create objects. |

Methods that report whether an operation worked return `True` or `False`.
Finding a playlist returns the matching `Playlist` object or `None`. The file
import method returns a list of playlists, including an empty list if it
cannot read the file.

## Using the menu

After login, the program shows these options. Most song actions first ask for
the playlist name. Entering a playlist name is case-insensitive, so `road
trip` can find a playlist saved as `Road Trip`.

1. **Create Playlist** asks for a name. Leading and trailing spaces are
   removed. A blank name or a name already in use is rejected.
2. **View Playlists** prints every playlist and its songs. An empty playlist
   appears with its name and no song rows beneath it.
3. **Add Song** asks for a playlist, song title, singer, and genre, then adds
   the song to that playlist.
4. **Change Song Details** asks for the playlist and current song title, then
   asks for the replacement title, singer, and genre. It changes the first
   matching song.
5. **Remove Song** asks for a playlist and title, then removes the first
   matching song.
6. **Sort Songs** orders the songs in one playlist by title, without
   distinguishing upper- and lowercase letters.
7. **Shuffle Songs** puts the songs in one playlist into a random order.
8. **Sort Playlists** orders all playlists by name, ignoring capitalization.
9. **Find Duplicate Songs** lists titles that occur in more than one playlist.
   It ignores capitalization in titles and lists each playlist name once.
10. **Rename Playlist** asks for the old and new names. The new name must not
    be blank or already belong to another playlist. A playlist can be renamed
    using a different capitalization of its own name.
11. **Delete Playlist** removes the selected playlist and all of its songs
    from the in-memory collection.
12. **Export Playlists** writes the current in-memory playlists to
    `playlists.txt`, replacing what was in the file.
13. **Import Playlists** reads `playlists.txt` and adds playlists that do not
    already exist in memory. If a name is already present, that imported
    playlist is skipped.
14. **Exit** closes the menu.

For the song actions, the search uses the playlist's name without regard to
capitalization or surrounding spaces. The title search for update and remove
also ignores capitalization. For example, entering `perfect` can find a song
stored as `Perfect`. When there are repeated matching titles in one playlist,
update or remove affects only the first one in the current order.

Changes to playlists are held in memory until they are exported. If the
program is closed before export, those changes are not written to the text
file. Importing does not replace existing playlists; it adds missing names.

## Example session

Here is one possible way to use the app after logging in:

1. Choose **1. Create Playlist** and enter `Study Mix`.
2. Choose **3. Add Song**, enter `Study Mix`, then fill in the song title,
   singer, and genre.
3. Choose **2. View Playlists** to check the playlist and song details.
4. Choose **12. Export Playlists** to save the playlist in `playlists.txt`.

The next time the app starts from the same project directory, it loads the
saved playlist from that file.

The project currently includes sample data. On startup, the app loads the
playlists already written in `playlists.txt`, including `Favourite Songs`,
`My Favourite Music`, `Pop Updated`, and `Rock`. The file has songs such as
`Perfect` and `Believer` in more than one playlist, so **Find Duplicate
Songs** can show those titles. Exporting after making changes replaces this
sample file with the current collection.

## Running the application

You need Python 3. From the project directory, you can create and activate a
virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Start the menu with:

```bash
python main.py
```

When asked to log in, use the credentials defined in `authentication.py`:

- **Username:** `user123`
- **Password:** `Givemetheykey123`

Enter a menu number from 1 to 14 and follow the prompts. To save changes,
choose **12. Export Playlists**. The program writes to `playlists.txt` in the
current working directory. **13. Import Playlists** reads that same file and
adds playlists whose names are not already loaded.

## Playlist file format

Each playlist starts with a `Playlist:` line. Song rows list the title, singer,
and genre separated by ` | `. Empty playlists have a marker line. For example:

```text
Playlist: Road Trip
Song: Example Song | Singer: Example Artist | Genre: Pop

Playlist: Quiet Time
No songs in this playlist.
```

The app reads this format when it starts and writes it when you export. The
file is plain text, so it can also be opened in a text editor. Each song is
written on one line and each playlist ends with a blank line. Keep the labels
and separators in place if you edit the file by hand. The import code expects
the `Playlist:`, `Song:`, `Singer:`, and `Genre:` labels and the ` | `
separator. A song row that does not split into three fields causes import to
report an error and return an empty list. Characters such as ` | ` inside a
song field can also make a row ambiguous to the current format.

When the app starts, it tries to read `playlists.txt` from the directory where
`python main.py` was run. If the file is missing, it reports the import error
and starts with no saved playlists. Export creates the file if needed, but
replaces its previous contents.

Here is what happens with an empty and a non-empty playlist during export:

```text
Playlist: Has Songs
Song: Example Song | Singer: Example Artist | Genre: Pop

Playlist: Empty One
No songs in this playlist.
```

The blank line is for readability. The importer skips it and continues with
the next playlist header.

## Tests

The tests use Python's built-in `unittest` framework. They cover authentication
and lockouts, playlist operations, duplicate-title behavior, and importing and
exporting files. Run them from the project directory with:

```bash
python -m unittest discover -v
```

The authentication tests check the third failed attempt, a login attempt
during a lockout, and a correct login after the lockout has expired. The
playlist tests cover creating and removing playlists, adding and sorting
songs, renaming, and duplicate titles. The file tests use temporary files to
check a normal save and load, an empty playlist, and a missing file. The test
files do not change the project's `playlists.txt` because their file checks
use temporary folders.

To check that the application files compile, run:

```bash
python -m py_compile *.py
```

## Notes and current limits

- The username and password are written directly in `authentication.py`. This
  is suitable for demonstrating the login flow in this project, but it is not
  a secure way to store real account credentials.
- Playlist and song information is only saved when the export option is used.
- The text format does not escape its separator, so avoid entering ` | ` as
  part of a song title, singer, or genre.
- The application uses terminal input and output; it does not have a graphical
  interface or connect to a music service.
- There is no automatic save after each menu action. Export before exiting if
  you want to keep changes.
- Duplicate titles are compared by title only. The singer and genre are not
  used to decide whether two songs are duplicates.
- The import option skips playlist names that are already loaded; it does not
  merge songs into an existing playlist with the same name.

## Repository

[GitHub: CET3016_MusicPlaylistSorter](https://github.com/shahompraksh/CET3016_MusicPlaylistSorter)
