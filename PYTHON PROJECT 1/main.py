import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import ollama
import threading
import time

recognizer = sr.Recognizer()


# ✅ FIXED SPEAK FUNCTION (fresh engine every time)
def speak(text):
    print("Jarvis speaking:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()


def ai_response(text):
    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': text}]
    )
    return response['message']['content']


# ✅ AI background me chalega
def handle_ai(c):
    speak("thinking")
    answer = ai_response(c)
    print("Jarvis:", answer)
    speak(answer)


def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open chess" in c:
        webbrowser.open("https://chess.com")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")

    elif "open whatsapp" in c:
        webbrowser.open("https://whatsapp.com")

    elif "test voice" in c:
        speak("voice system working perfectly")

    elif c.startswith("play"):
         song = c.replace("play ", "").strip().lower()

         if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
         else:
          speak("song not found")
    elif "stop" in c or "exit" in c:
        speak("Goodbye")
        exit()

    else:
        threading.Thread(target=handle_ai, args=(c,)).start()


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    speak("Jarvis voice test successful...")

    while True:
        print("Recognizing...")

        try:
            with sr.Microphone() as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio)
            print("Heard:", word)

            # ✅ flexible detection
            if "jarvis" in word.lower():
                print("Wake word detected")

                speak("Yes")
                time.sleep(0.5)   # ✅ mic conflict fix

                with sr.Microphone() as source:
                    print("Jarvis active...")
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                command = recognizer.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

        except sr.UnknownValueError:
            print("Didn't catch that")

        except sr.WaitTimeoutError:
            print("Listening timeout")

        except Exception as e:
            print("Error:", e)