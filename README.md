# Spotify MP3 Downloader & Player

A lightweight command-line tool written in Python that downloads tracks, albums, and playlists from Spotify as MP3 files using `spotdl` and plays them back directly in the terminal via `pygame`.

## Features

- **Spotify URL Downloads:** Download single tracks, full albums, or entire playlists directly into a local `music/` folder.
- **Resume Support:** Re-running a download on an existing playlist automatically skips tracks that have already been downloaded.
- **Built-in Terminal Audio Player:** Browse downloaded MP3s, play a single song, or queue all downloaded tracks sequentially.
- **Interactive Playback Controls:** Pause, resume, skip tracks, or stop playback mid-queue without exiting the application.

## Requirements

- **Python 3.8+**
- **FFmpeg** (required by `spotdl` for MP3 audio conversion)
- **Python Packages:**
  - `spotdl`
  - `pygame-ce` (or `pygame`)

## Installation

1. **Clone or download the project directory:**
   ```bash
   cd /path/to/dkd
