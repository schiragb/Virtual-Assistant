import webbrowser

music = {
    "Rap God": "https://www.youtube.com/watch?v=XbGs_qK2PQA&list=RDXbGs_qK2PQA&start_radio=1",
    "saiyaara": "https://www.youtube.com/watch?v=BSJa1UytM8w&list=RDBSJa1UytM8w&start_radio=1",
    "dhun": "https://www.youtube.com/watch?v=cUmUOb7j3dc&list=RDcUmUOb7j3dc&start_radio=1"
}

def play_music(song=None):
    if song:
        song = song.strip().lower()
        if song in music:
            webbrowser.open(music[song])
        else:
            print("Song not found.")
    else:
        # Default behavior: play first song
        webbrowser.open(next(iter(music.values())))
