import speech_recognition as sr 
import webbrowser
import pyttsx3

# Initialize once outside the loop
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif "open chat gpt" in c:
        webbrowser.open("https://chat.openai.com/")
    else:
        speak("I heard you say " + c + " but I don't have a command for that yet.")

if __name__ == "__main__":
    speak("Initializing jarvis....")
    
    while True:
        try:
            with sr.Microphone() as source:
                # Adjust for ambient noise once to improve accuracy
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening for wake word...")
                
                # Listen for the wake word
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)
                word = recognizer.recognize_google(audio)
                
                if word.lower() == "jarvis":
                    speak("yes boss")
                    
                    # Listen for the actual command immediately after
                    print("Jarvis Active. Listening for command...")
                    # Note: We are still using the same 'source' context here
                    audio_command = recognizer.listen(source)
                    command = recognizer.recognize_google(audio_command)
                    
                    print(f"User said: {command}")
                    processCommand(command)

        except sr.UnknownValueError:
            # This happens if it hears sound but can't match it to words
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
        except Exception as e:
            print(f"Error: {e}")