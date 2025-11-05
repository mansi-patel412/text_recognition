import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160) # words per minute
engine.setProperty('volume', 1.0) # 0.0 to 1.0


text = "hello.!my name is mansi."
engine.say(text)
engine.runAndWait()