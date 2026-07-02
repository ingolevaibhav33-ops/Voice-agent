from agent import ask_ai
from stt import listen
from tts import speak


EXIT_COMMANDS: set[str] = {"exit", "quit", "stop"}


def should_exit(text: str) -> bool:
    """Return True when the user asks the assistant to stop."""
    return text.strip().lower() in EXIT_COMMANDS


def main() -> None:
    """Run the voice assistant conversation loop."""
    print("Voice assistant started. Say 'exit', 'quit', or 'stop' to end.")

    while True:
        try:
            print("Listening...")
            user_text = listen()

            if user_text is None:
                continue

            print(f"You: {user_text}")

            if should_exit(user_text):
                goodbye = "Goodbye!"
                print(f"Gemini: {goodbye}")
                speak(goodbye)
                break

            response = ask_ai(user_text)
            print(f"Gemini: {response}")
            speak(response)

        except KeyboardInterrupt:
            print("\nExiting voice assistant.")
            speak("Goodbye!")
            break
        except Exception as exc:
            # Keep the assistant alive if one turn fails unexpectedly.
            print(f"Unexpected error: {exc}")
            speak("Sorry, something went wrong. Please try again.")


if __name__ == "__main__":
    main()
