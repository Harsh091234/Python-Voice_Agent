from speech.recorder import AudioRecorder
from speech.transcriber import SpeechTranscriber
from data.exit_commands import EXIT_WORDS
from ai.chat import ChatAgent

def main():

    recorder = AudioRecorder()

   
    transcriber = SpeechTranscriber()
    chat = ChatAgent()

    while True:

        recorder.record()

        text = transcriber.transcribe("audio/temp.wav")
        if not text:
            continue
        print("\nYou:", text)
        command = text.lower().strip()

        if any(word in command for word in EXIT_WORDS):
            print("Goodbye!")
            break

        response = chat.ask(text)

        print("\nAI:", response)



if __name__ == "__main__":
    main()