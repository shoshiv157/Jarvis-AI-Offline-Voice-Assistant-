from voice import record_audio
from transcribe import speech_to_text
from ai import ask_ai
from speak import speak

print("🎤 Say something...\n")

audio = record_audio()

text = speech_to_text(audio)
print(f"\n🧑 You: {text}")

reply = ask_ai(text)
print(f"\n🤖 Jarvis: {reply}")

speak(reply)