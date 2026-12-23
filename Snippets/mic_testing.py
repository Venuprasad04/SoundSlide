import sounddevice as sd
import numpy as np
import time 
THRESHOLD=0.005
COOL_DOWN=1.0
LAST_SNAP_TIME=0.0
def audio_callback(indata,frames,times_info,status):
    global LAST_SNAP_TIME
    volume=np.sqrt(np.mean(np.abs(indata)**2))
    current_time=time.time()
    if volume > THRESHOLD and current_time - LAST_SNAP_TIME > COOL_DOWN:
        print("Snap detected!")
        LAST_SNAP_TIME = current_time
    print(f"Volume: {volume:.4f}")
print("Snapslide -Microphone Test")
print("Speak into your microphone and observe the volume levels.")
print("Press Ctrl+C to stop the test.")
with sd.InputStream(channels=2,
samplerate=44100,
 blocksize=2048,
 callback=audio_callback
 ):
    sd.sleep(15000)


 