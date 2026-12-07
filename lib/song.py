class Song:
    count = 0
    genre_count = {}
    artist_count = {}
    genres = []
    artists = []

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        cls = type(self)
        cls.count += 1
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
        cls.genres = list(cls.genre_count)
        cls.artists = list(cls.artist_count)
