import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
load_dotenv()

PLIST_ID = "spotify:playlist:7tZYnNh4A6DY7eWiY68Bfz"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="playlist-read-private"))
for i, item in enumerate(sp.playlist_tracks(PLIST_ID)['items'], 1):
    t = item['track']
    print(f"{i}. {t['artists'][0]['name']} – {t['name']}")
