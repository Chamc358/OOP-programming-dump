class Song:
    def __init__(self, title, artist, duration):
        self._title = title
        self._artist = artist
        self._duration = duration

    def duration(self):
        return self._duration

    def __str__(self):
        minutes = self._duration // 60 
        seconds = self._duration % 60
        return f"{self._title} - {self._artist} - {minutes}:{seconds}"   

class Playlist:
    def __init__(self, playlistName):
        self.playlistName = playlistName
        self._songs = []

    def add_songs(self, song):
        self._songs.append(song)

    def remove_songs(self, song):
        if song in self._songs:
            self._songs.remove(song)

    def total_length(self):
        return len(self._songs)

    def total_time(self):
        playlist_time = 0
        for song in self._songs:
            playlist_time += song.duration()
        return playlist_time // 60

    
    def __str__(self):
        output = f"Playlist: {self.playlistName} - {self.total_length()} songs approx. {self.total_time()} minutes"
        for song in self._songs:
            output += f"\n{song}"

        return output
        

def test_playlist():
    playlist = Playlist("My Playlist")

    song1 = Song("Blinding Lights", "The Weeknd", 200)
    song2 = Song("As It Was", "Harry Styles", 168)
    song3 = Song("Levitating", "Dua Lipa", 203)

    playlist.add_songs(song1)
    playlist.add_songs(song2)
    playlist.add_songs(song3)

    print(playlist)

test_playlist()