import speech_recognition as sr
import pyttsx3


listener = sr.Recognizer()
print ("This ai is Listener............")
def take_command():
    try:
        with sr.Microphone() as source :
            print("Listener this ready to Microphone....")
            voice = listener.listen(source)
            command = listener.recognize_google()
            command = command.lower()
    except:
        pass
    return command

def run_ai_agent():
    command = take_command()


take_command()