from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

#indexing-------------------------------------------------------------
# extraction of the youtube api key

def get_transcript(video_id):

    youtube_api = YouTubeTranscriptApi()
    transcript_list = youtube_api.fetch(video_id, languages=["ro"])
    
    # now we have the list but had some chunks in it, so lets join them
    transcript = " ".join(snippet.text for snippet  in transcript_list)
    # print(transcript)
    
    return transcript
    