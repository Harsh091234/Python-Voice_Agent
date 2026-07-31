from faster_whisper import WhisperModel


class SpeechTranscriber:

    def __init__(
        self,
        model_size="base",
        device="cpu",
        compute_type="int8"
    ):
        print("Loading Whisper model...")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

        print("Whisper loaded!")

    def transcribe(self, audio_path):

        segments, info = self.model.transcribe(
            audio_path,
            beam_size=5
        )

        text = ""

        for segment in segments:
            text += segment.text + " "

        return text.strip()