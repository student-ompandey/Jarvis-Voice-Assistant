import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLibary   # ye teri dictionary file hai jisme songs ke links hai

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)  # pause taki voice complete ho

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif c.startswith("play"):
        try:
            song = c.replace("play", "").strip()   # "play sultan" -> "sultan"
            if song in musicLibary.music:
                speak(f"Playing {song}")
                link = musicLibary.music[song]
                webbrowser.open(link)
            else:
                speak(f"Sorry, I don't know the song {song}")
        except Exception as e:
            speak("Error while playing music")
            print("Music error:", e)

    elif "exit" in c or "quit" in c:
        speak("Goodbye!")
        exit()

    else:
        speak("Sorry, I can only open Google, YouTube or play songs for now.")

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    r = sr.Recognizer()

    while True:
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("listening...")
                audio = r.listen(source, timeout=10, phrase_time_limit=5)

            word = r.recognize_google(audio)
            print("Heard:", word)

            if word.lower() == "jarvis":
                speak("ya")  
                print("Jarvis replied: ya")

                with sr.Microphone() as source:
                    print("Jarvis Active... Speak your command")
                    audio = r.listen(source, timeout=10, phrase_time_limit=8)
                    command = r.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except Exception as e:
            print("Error ; {0}".format(e))
