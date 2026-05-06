import requests

from backend.app.config import YOUTUBE_API_KEY



def get_youtube_courses(skill):

    search_url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": f"{skill} full course",
        "key": YOUTUBE_API_KEY,
        "maxResults": 3,
        "type": "video"
    }

    response = requests.get(search_url, params=params)

    data = response.json()

    videos = []

    if "items" not in data:
        return videos

    for item in data["items"]:

        video_id = item["id"]["videoId"]

        title = item["snippet"]["title"]

        url = f"https://www.youtube.com/watch?v={video_id}"

        videos.append({
            "title": title,
            "url": url
        })

    return videos