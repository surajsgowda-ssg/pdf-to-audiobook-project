import fitz
import pyttsx3

doc = fitz.open("sample.pdf")

text = ""
for page in doc:
    text += page.get_text()

engine = pyttsx3.init()
engine.say(text)
engine.runAndWait()

print("Audio played successfully")