import pyttsx3


def callspeech(text_of_user):
    engine = pyttsx3.init()

    engine.setProperty("rate", 125)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[2].id)

    engine.say(text_of_user)
    engine.runAndWait()
