import speech_recognition
'''
def run_ai():
    recon = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as sourch :
        print("Now speak .....")
        audio = recon.listen(sourch)
    words = recon.recognize_google(audio)
    print(words)

while True:
    run_ai()
    '''

def new_ai_agent():
    recone = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as open_now:
        print("Speaking now .......")
        audios = recone.listen(open_now)
        command = recone.recognize_google(audios)
        if 'hello' in command:
            command = command.replace('hello', '')
        print(command)
while True:
    new_ai_agent()
