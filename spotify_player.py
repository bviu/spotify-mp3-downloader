import os
import select
import subprocess
import sys
import pygame

DOWNLOAD_DIR = "music"


def download_from_spotify(spotify_url):
    """Downloads all tracks from a Spotify track, album, or playlist URL as MP3s."""
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    print(f"\nDownloading all tracks to '{DOWNLOAD_DIR}/'...")

    try:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "spotdl",
                "download",
                spotify_url,
                "--format",
                "mp3",
                "--threads",
                "2",
                "--output",
                os.path.join(DOWNLOAD_DIR, "{artists} - {title}.{output-ext}"),
            ],
            check=True,
        )
        print("\nDownload complete!")
    except KeyboardInterrupt:
        print("\nDownload interrupted. Re-run with the same URL to resume remaining tracks.")
    except subprocess.CalledProcessError as e:
        print(f"\nDownload hit an error (exit code {e.returncode}). Re-run the same URL to retry remaining tracks.")
    except FileNotFoundError:
        print("\nError: Python executable or spotdl module not found.")


def find_mp3_files(root_dir):
    """Recursively collects all .mp3 file paths inside root_dir."""
    mp3_files = []
    for current_root, _, files in os.walk(root_dir):
        for filename in sorted(files):
            if filename.lower().endswith(".mp3"):
                mp3_files.append(os.path.join(current_root, filename))
    return mp3_files


def play_mp3_folder():
    """Lists downloaded MP3s and plays the selected track or entire queue."""
    if not os.path.exists(DOWNLOAD_DIR):
        print("No music folder found. Download something first!")
        return

    tracks = find_mp3_files(DOWNLOAD_DIR)
    if not tracks:
        print("No MP3 files found in the music folder.")
        return

    print("\n--- Downloaded Tracks ---")
    for idx, filepath in enumerate(tracks, start=1):
        rel_name = os.path.relpath(filepath, DOWNLOAD_DIR)
        print(f"{idx}. {rel_name}")

    try:
        choice = input("\nEnter track number to play (or 'a' to play all): ").strip().lower()
    except KeyboardInterrupt:
        print("\nCancelled.")
        return

    if choice == "a":
        queue = tracks
    elif choice.isdigit() and 1 <= int(choice) <= len(tracks):
        queue = [tracks[int(choice) - 1]]
    else:
        print("Invalid selection.")
        return

    if not pygame.mixer.get_init():
        pygame.mixer.init()

    try:
        for filepath in queue:
            rel_name = os.path.relpath(filepath, DOWNLOAD_DIR)
            print(f"\nNow playing: {rel_name}")
            print("Press Enter to pause/resume, type 's' + Enter to skip, or 'q' + Enter to stop queue.")

            pygame.mixer.music.load(filepath)
            pygame.mixer.music.play()
            paused = False

            while pygame.mixer.music.get_busy() or paused:
                readable, _, _ = select.select([sys.stdin], [], [], 0.1)
                if readable:
                    cmd = sys.stdin.readline().strip().lower()
                    if cmd == "":
                        if paused:
                            pygame.mixer.music.unpause()
                            paused = False
                            print("Resumed.")
                        else:
                            pygame.mixer.music.pause()
                            paused = True
                            print("Paused.")
                    elif cmd == "s":
                        pygame.mixer.music.stop()
                        print("Skipped.")
                        break
                    elif cmd == "q":
                        pygame.mixer.music.stop()
                        print("Stopped queue.")
                        return
    except KeyboardInterrupt:
        pygame.mixer.music.stop()
        print("\nPlayback stopped.")


def main():
    while True:
        print("\n=== Spotify MP3 Downloader & Player ===")
        print("1. Download from Spotify URL")
        print("2. Play downloaded MP3s")
        print("3. Exit")

        try:
            option = input("Choose an option (1-3): ").strip()
        except KeyboardInterrupt:
            print("\nExiting.")
            break

        if option == "1":
            try:
                url = input("Paste Spotify track, album, or playlist URL: ").strip()
            except KeyboardInterrupt:
                print("\nDownload cancelled.")
                continue
            if url:
                download_from_spotify(url)
            else:
                print("No URL entered.")
        elif option == "2":
            play_mp3_folder()
        elif option == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Choose 1-3.")


if __name__ == "__main__":
    main()