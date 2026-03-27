# Kana Flashcards

A terminal-based flashcard application built with Python and [Textual](https://github.com/Textualize/textual) for learning Japanese Hiragana and Katakana. It functions similarly to Anki, but entirely in your terminal!

## Features

- **Hiragana and Katakana Decks**: Practice full syllabaries including main characters and digraphs.
- **Sleek Terminal UI**: Responsive, centered design using the Textual framework.
- **Session Persistence**: Quit anytime and resume right where you left off. State is automatically saved locally.
- **Accuracy Tracking**: Tracks the total times you've answered each character and your correct percentage.

## Installation

1. Ensure you have Python 3 installed.
2. Clone or download this repository.
3. Install the required dependency:
   ```bash
   pip install textual
   ```

## Usage

Run the main application file from your terminal:

```bash
python tui_flashcards.py
```

- Navigate the menu to start a new deck or resume an active session.
- Type the romaji for the character shown.
- Press `Enter` to submit your answer and clear the feedback.
