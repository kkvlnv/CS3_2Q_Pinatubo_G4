# Kristienne Kayla M. Villanueva
from Cara import Song
from Navarro import Playlist

playlist = Playlist("My Playlist")

while True:
  print("Music Playlist\n")
  print("1. Add")
  print("2. Get")
  print("3. Get All")
  print("4. Remove")
  print("5. Exit")

  choice = input("\nWhat would you like to do? ").lower()

  if choice == "1" or choice == "add":
      print("\nAdd Song\n")

      title = input("Enter song title: ")
      artist = input("Enter artist: ")
      album = input("Enter album: ")
      duration = input("Enter duration: ")
      genre = input("Enter genre: ")

      song = Song(title, artist, album, duration, genre)
      playlist.add(song)

  elif choice == "2" or choice == "get":
      print("\nGet Song\n")

      title = input("Enter song title: ")
      song = playlist.getBy(title)

      if song is not None:
          print("\nSong found!")
          print("Title:", song.title)
          print("Artist:", song.artist)
          print("Album:", song.album)
          print("Duration:", song.duration)
          print("Genre:", song.genre)
      else:
          print("Song not found.")
        
    elif choice == "3" or choice == "get all":
          print("\nAll Songs\n")

          songs = playlist.getAll()

          if len(songs) > 0:
            for song in songs:
                print(song)
          else:
            print("Your playlist is empty.")

    elif choice == "4" or choice == "remove":
          print("\nRemove Song\n")

          title = input("Enter song title to remove: ")

          if playlist.removeBy(title):
              print("Song removed successfully!")
          else:
              print("Song not found.")

    elif choice == "5" or choice == "exit":
        print("\nBye!")
        break

    else:
        print("Invalid choice. Please try again.")
