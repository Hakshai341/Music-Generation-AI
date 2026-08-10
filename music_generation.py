import random

# Sample music notes
notes = ["C", "D", "E", "F", "G", "A", "B"]

# Create a simple transition map
transitions = {
    "C": ["D", "E", "G"],
    "D": ["E", "F", "A"],
    "E": ["F", "G", "C"],
    "F": ["G", "A", "D"],
    "G": ["A", "B", "E"],
    "A": ["B", "C", "F"],
    "B": ["C", "D", "G"]
}

def generate_music(length=20):
    """Generate a simple AI-based melody."""
    current_note = random.choice(notes)
    melody = [current_note]

    for _ in range(length - 1):
        current_note = random.choice(transitions[current_note])
        melody.append(current_note)

    return melody


def save_music(melody, filename="generated_music.txt"):
    """Save generated melody to a text file."""
    with open(filename, "w") as file:
        file.write(" ".join(melody))


# Generate music
melody = generate_music(30)

print("🎵 AI Generated Music:")
print(" - ".join(melody))

# Save the generated music
save_music(melody)

print("\nMusic saved as generated_music.txt")
