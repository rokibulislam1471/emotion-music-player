import webbrowser

EMOTION_TO_SEARCH = {
    "happy":    "happy upbeat pop music",
    "sad":      "sad acoustic music playlist",
    "angry":    "intense metal music playlist",
    "fear":     "calm ambient relaxing music",
    "surprise": "energetic electronic music",
    "neutral":  "lofi chill study music",
    "disgust":  "indie alternative music",
}

def play_music_for_emotion(emotion):
    print(f"Finding music for emotion: {emotion}")

    search_query = EMOTION_TO_SEARCH.get(emotion, "chill lofi music")

    # Open YouTube search in browser
    youtube_url = f"https://www.youtube.com/results?search_query={search_query.replace(' ', '+')}"
    webbrowser.open(youtube_url)

    print(f"Opening YouTube with: {search_query}")
    return search_query, "YouTube"