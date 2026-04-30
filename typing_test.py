import time
import random
import os

# Hardcoded text so we don't need any external text files
PROMPTS = [
    "The quick brown fox jumps over the lazy dog.",
    "A single Python file can contain an entire universe of logic.",
    "Debugging is like being the detective in a crime movie where you are also the murderer.",
    "Talk is cheap. Show me the code.",
    "Simplicity is the soul of efficiency.",
    "Programs must be written for people to read, and only incidentally for machines to execute."
]

def clear_screen():
    """Clears the terminal screen for a cleaner UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    print("Welcome to the Terminal Typing Test! ⌨️")
    print("-" * 40)
    input("Press ENTER when you are ready to start...")
    
    # Pick a random sentence
    sentence = random.choice(PROMPTS)
    clear_screen()
    print("Type the following sentence as fast as you can:\n")
    print(f"👉 {sentence}\n")
    
    # Start the timer exactly when the user is prompted
    start_time = time.time()
    user_input = input("📝: ")
    end_time = time.time()
    
    # --- Calculations ---
    time_taken = end_time - start_time
    
    # WPM Calculation: (Total words typed / Time in seconds) * 60
    # We use the length of the user's input split by spaces to count words
    words = len(user_input.split())
    wpm = round((words / time_taken) * 60)
    
    # Accuracy Calculation: Compare character by character
    correct_chars = sum(1 for expected, typed in zip(sentence, user_input) if expected == typed)
    
    # Prevent division by zero if the user just hits enter immediately
    if len(sentence) > 0:
        accuracy = round((correct_chars / len(sentence)) * 100, 2)
    else:
        accuracy = 0.0
    
    # --- Results ---
    print("\n" + "-" * 40)
    print("📊 YOUR RESULTS")
    print("-" * 40)
    print(f"⏱️  Time taken: {round(time_taken, 2)} seconds")
    print(f"🚀 Speed:      {wpm} WPM")
    print(f"🎯 Accuracy:   {accuracy}%")
    print("-" * 40)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Handles the user pressing Ctrl+C gracefully
        print("\n\nExiting typing test. Goodbye!")