import sounddevice as sd
import numpy as np
def audio_callback(indata,frames,times_info,status):
    volume=np.max(np.abs(indata))
    print(f"Volume: {volume:.4f}")
print("Snapslide -Microphone Test")
print("Speak into your microphone and observe the volume levels.")
print("Press Ctrl+C to stop the test.")
with sd.InputStream(channels=1,
samplerate=44100,
 blocksize=2048,
 callback=audio_callback
 ):
     while True:
            sd.sleep(1000)