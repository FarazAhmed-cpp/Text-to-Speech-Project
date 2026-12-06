import pyttsx3


speaker = pyttsx3.init()

text = input("Enter Text: ")

speaker.say(text)
speaker.runAndWait()

