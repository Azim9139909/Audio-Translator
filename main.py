from googletrans import Translator
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

duration = 5  # time for recording
sample_rate = 44100

print("Talk...")
recording = sd.rec(
  int(duration * sample_rate), # recording duration in templates
  samplerate=sample_rate,      # sampling rate
  channels=1,                  # 1 — is mono
  dtype="int16")               # audio data format
sd.wait() # waiting for end of recording

wav.write("output.wav", sample_rate, recording)
print("The recording has been finished, now recognizing...")
#["fr", "ja", "de", "it", "ko", "es", "ru", "pt", "id", "pl", "tr"]
lang = input("Enter the language code for translation (for example, 'fr' — french, 'es' — spanish, 'ja' — japanese): ")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="en-EN")
    print("You said:", text)
    translator = Translator()
    translated = translator.translate(text, dest= lang)  
except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
    print("Speech recognition failed.")
except sr.RequestError as e:             # - если нет интернета или API недоступен
    print(f"Service error: {e}")
