import speech_recognition as sr

# Create recognizer object
recognizer = sr.Recognizer()

# Load audio file (must be in same folder)
with sr.AudioFile("sample.wav") as source:
    print("Processing audio...")
    audio = recognizer.record(source)

# Convert speech to text
try:
    text = recognizer.recognize_google(audio)
    print("\nTranscription:")
    print(text)

except sr.UnknownValueError:
    print("Could not understand audio")

except sr.RequestError:
    print("Network error")
    