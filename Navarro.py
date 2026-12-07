# Angelo Derick M. Navarro
from Cara import Song

class Playlist:
    def __init__(self, name="My Playlist"):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def getByTitle(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    def getAll(self):
        return self.songs

    def removeByTitle(self, title):
        index = 0
        found = False
        for song in self.songs:
            if song.title.lower() == title.lower():
                found = True
                break
            index = index + 1
        if found:
            self.songs.pop(index)
            return True
        return False

    def count(self):
        total = 0
        for song in self.songs:
            total = total + 1
        return total
