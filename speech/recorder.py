import sounddevice as sd
import soundfile as sf


class AudioRecorder:

    def __init__(self,
                 sample_rate=16000,
                 channels=1,
                 duration=5):

        self.sample_rate = sample_rate
        self.channels = channels
        self.duration = duration

        # Automatically find Realtek microphone
        self.device = self.find_realtek_microphone()

    def find_realtek_microphone(self):
        devices = sd.query_devices()

        for index, device in enumerate(devices):
            if device["max_input_channels"] > 0 and "Realtek" in device["name"]:
                print(f"Using microphone: {device['name']}")
                return index

        raise RuntimeError("Realtek microphone not found.")

    def record(self, filename="audio/temp.wav"):

        print("Listening...")

        recording = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32",
            device=self.device
        )

        sd.wait()

        sf.write(filename, recording, self.sample_rate)

        print("Saved:", filename)