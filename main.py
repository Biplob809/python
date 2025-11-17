
import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import wikipedia
import pyjokes



listener = sr.Recognizer()
alexa = pyttsx3.init()
voices = alexa.getProperty('voices')
alexa.setProperty('voice', voices[1].id)
def talk(text):
    alexa.say(text)
    alexa.runAndWait()
print("Ready to speak......")
def take_command():
    try:
        with sr.Microphone() as source :
            print("listener is ready MicroPhone.......")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if "alexa" in command:
               # print(command)
               command = command.replace('alexa', '')
    except:
        pass
    return command
def run_alexa():
    comand = take_command()
    if 'time' in comand :
        time = datetime.datetime.now().strftime("%I:%H %p")
        print(f"Current Time : {time}")
        talk(time)
    elif 'play' in comand :
       # print(comand)
       song = comand.replace('play', '')
       talk('Plaing.... '+song)
       pywhatkit.playonyt(song)
    elif 'tell me about' in comand:
        look_for = comand.replace('tell me about', '')
        info = wikipedia.summary(look_for, 1)
        print(info)
        talk(info)
    elif 'joke' in comand:
        talk(pyjokes.get_joke())
    elif 'date' in comand:
        talk("Sorry, I have a Boy friesnd. You have rejective now.And empress now another girl.")

while True:
    run_alexa()

