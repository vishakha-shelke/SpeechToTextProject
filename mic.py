import speech_recognition as sr

# Create recognizer object
r = sr.Recognizer()

print("Starting microphone...")

# Use microphone as input source
with sr.Microphone() as source:
    print("🎤 Speak something...")
    
    # Adjust for background noise
    r.adjust_for_ambient_noise(source)

    # Listen to your voice
    audio = r.listen(source)

try:
    # Convert speech to text using Google
    text = r.recognize_google(audio)
    
    print("\n📝 You said:")
    print(text)

except sr.UnknownValueError:
    print("❌ Sorry, could not understand audio")

except sr.RequestError:
    print("❌ Network error. Check internet connection")