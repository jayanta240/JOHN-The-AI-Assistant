import speech_recognition as sr
import webbrowser
import musicLibary
import google.generativeai as genai
from gtts import gTTS
import pygame
import os
import datetime
import io
from youtubesearchpython import VideosSearch # Import the new library

# Configure the Gemini API key
genai.configure(api_key="AIzaSyAjAIolIop3z9s1LqK33Uu-sZVQKWghehs")

def speak(text):
    # (Same speak function as before)
    try:
        tts = gTTS(text)
        audio_stream = io.BytesIO()
        tts.write_to_fp(audio_stream)
        audio_stream.seek(0)
        
        pygame.mixer.init()
        pygame.mixer.music.load(audio_stream)
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
        pygame.mixer.music.unload()
        audio_stream.close()
        
    except Exception as e:
        print(f"Error in speak function: {e}")

def aiProcess(command):
    # (Same aiProcess function as before)
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(command)
        return response.text
    except Exception as e:
        print(f"Error in AI processing: {e}")
        return "I'm sorry, I'm having trouble connecting to the service."

def processCommand(c):
    c = c.lower()
    
    # Check for simple, fast tasks first
    if "what is the date" in c:
        today = datetime.date.today()
        speak(f"Today's date is {today.strftime('%B %d, %Y')}")
    elif "what is the time" in c:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")
    elif "hello" in c:
        speak("Hello there! How can I help you?")

    # Handle hard-coded commands
    elif "open google" in c:
        speak("Opening Google.")
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        speak("Opening YouTube.")
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c:
        speak("Opening Facebook.")
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c:
        speak("Opening LinkedIn.")
        webbrowser.open("https://linkedin.com")
    
    # **UPDATED MUSIC PLAYBACK LOGIC**
    elif c.startswith("play "):
        song_title = c.split(" ", 1)[1]
        search_query = f"{song_title} official music video"
        speak(f"Searching YouTube for {song_title}.")
        try:
                # Use the VideosSearch class to find the video
                videos_search = VideosSearch(search_query, limit = 1)
                result = videos_search.result()
                
                # Extract the URL from the search result
                if result['result']:
                    video_url = result['result'][0]['link']
                    webbrowser.open(video_url)
                else:
                    speak(f"Sorry, I couldn't find any videos for {song_title} on YouTube.")
        except Exception as e:
                speak(f"An error occurred while searching YouTube: {e}")
                
    # Fallback to AI for all other commands
    else:
        speak("Searching for an answer.")
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing John...")
    while True:
        r = sr.Recognizer()
        print("Listening for 'hello'...")
        try:
            with sr.Microphone() as source:
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
                word = r.recognize_google(audio)
            
            if word.lower() == "hello":
                speak("Yes?")
                print("John is active. Listening for command...")
                with sr.Microphone() as source:
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")