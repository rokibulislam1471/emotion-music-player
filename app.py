from emotion_detector import detect_emotion
from music_player import play_music_for_emotion

print("=== Emotion Music Player ===")
print("Detecting your emotion...")

emotion = detect_emotion()
print(f"Your emotion is: {emotion.upper()}")

print("Finding music for your mood...")
track, artist = play_music_for_emotion(emotion)

if track:
    print(f"\n🎵 Now playing: {track} by {artist}")
    print("Check your Spotify app!")
else:
    print("Could not play music. Make sure Spotify is open!")