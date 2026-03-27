import random
from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Header, Footer, Button, Static, Input, Label
from textual.screen import Screen
from textual.binding import Binding

import data_manager

HIRAGANA = {
    'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
    'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
    'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so',
    'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to',
    'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
    'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho',
    'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
    'や': 'ya', 'ゆ': 'yu', 'よ': 'yo',
    'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro',
    'わ': 'wa', 'を': 'wo', 'ん': 'n',
    'が': 'ga', 'ぎ': 'gi', 'ぐ': 'gu', 'げ': 'ge', 'ご': 'go',
    'ざ': 'za', 'じ': 'ji', 'ず': 'zu', 'ぜ': 'ze', 'ぞ': 'zo',
    'だ': 'da', 'ぢ': 'ji', 'づ': 'zu', 'で': 'de', 'ど': 'do',
    'ば': 'ba', 'び': 'bi', 'ぶ': 'bu', 'べ': 'be', 'ぼ': 'bo',
    'ぱ': 'pa', 'ぴ': 'pi', 'ぷ': 'pu', 'ぺ': 'pe', 'ぽ': 'po',
    'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo',
    'しゃ': 'sha', 'しゅ': 'shu', 'しょ': 'sho',
    'ちゃ': 'cha', 'ちゅ': 'chu', 'ちょ': 'cho',
    'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo',
    'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo',
    'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo',
    'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo',
    'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo',
    'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo',
    'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'byo',
    'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo',
}

KATAKANA = {
    'ア': 'a', 'イ': 'i', 'ウ': 'u', 'エ': 'e', 'オ': 'o',
    'カ': 'ka', 'キ': 'ki', 'ク': 'ku', 'ケ': 'ke', 'コ': 'ko',
    'サ': 'sa', 'シ': 'shi', 'ス': 'su', 'セ': 'se', 'ソ': 'so',
    'タ': 'ta', 'チ': 'chi', 'ツ': 'tsu', 'テ': 'te', 'ト': 'to',
    'ナ': 'na', 'ニ': 'ni', 'ヌ': 'nu', 'ネ': 'ne', 'ノ': 'no',
    'ハ': 'ha', 'ヒ': 'hi', 'フ': 'fu', 'ヘ': 'he', 'ホ': 'ho',
    'マ': 'ma', 'ミ': 'mi', 'ム': 'mu', 'メ': 'me', 'モ': 'mo',
    'ヤ': 'ya', 'ユ': 'yu', 'ヨ': 'yo',
    'ラ': 'ra', 'リ': 'ri', 'ル': 'ru', 'レ': 're', 'ロ': 'ro',
    'ワ': 'wa', 'ヲ': 'wo', 'ン': 'n',
    'ガ': 'ga', 'ギ': 'gi', 'グ': 'gu', 'ゲ': 'ge', 'ゴ': 'go',
    'ザ': 'za', 'ジ': 'ji', 'ズ': 'zu', 'ゼ': 'ze', 'ゾ': 'zo',
    'ダ': 'da', 'ヂ': 'ji', 'ヅ': 'zu', 'デ': 'de', 'ド': 'do',
    'バ': 'ba', 'ビ': 'bi', 'ブ': 'bu', 'ベ': 'be', 'ボ': 'bo',
    'パ': 'pa', 'ピ': 'pi', 'プ': 'pu', 'ペ': 'pe', 'ポ': 'po',
    'キャ': 'kya', 'キュ': 'kyu', 'キョ': 'kyo',
    'シャ': 'sha', 'シュ': 'shu', 'ショ': 'sho',
    'チャ': 'cha', 'チュ': 'chu', 'チョ': 'cho',
    'ニャ': 'nya', 'ニュ': 'nyu', 'ニョ': 'nyo',
    'ヒャ': 'hya', 'ヒュ': 'hyu', 'ヒョ': 'hyo',
    'ミャ': 'mya', 'ミュ': 'myu', 'ミョ': 'myo',
    'リャ': 'rya', 'リュ': 'ryu', 'リョ': 'ryo',
    'ギャ': 'gya', 'ギュ': 'gyu', 'ギョ': 'gyo',
    'ジャ': 'ja', 'ジュ': 'ju', 'ジョ': 'jo',
    'ビャ': 'bya', 'ビュ': 'byu', 'ビョ': 'byo',
    'ピャ': 'pya', 'ピュ': 'pyu', 'ピョ': 'pyo',
}

def get_full_dict():
    return {**HIRAGANA, **KATAKANA}

def get_deck_chars(deck_name):
    if deck_name == "Hiragana":
        return list(HIRAGANA.keys())
    elif deck_name == "Katakana":
        return list(KATAKANA.keys())
    else:
        return list(HIRAGANA.keys()) + list(KATAKANA.keys())

def get_answer(char):
    if char in HIRAGANA: return HIRAGANA[char]
    if char in KATAKANA: return KATAKANA[char]
    return ""

class MenuScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        
        with Vertical(id="menu-container"):
            yield Static("Welcome to TUI Kana Flashcards!", id="title")
            
            data = data_manager.load_data()
            session = data_manager.get_active_session(data)
            
            if session and len(session["remaining"]) > 0:
                deck_name = session["deck_name"]
                rem = len(session["remaining"])
                yield Button(f"Resume {deck_name} Deck ({rem} remaining)", id="resume_deck", variant="warning")
                yield Button("Cancel active session", id="cancel_session", variant="error")
            else:
                yield Button("Start Hiragana Deck", id="start_hiragana", variant="primary")
                yield Button("Start Katakana Deck", id="start_katakana", variant="primary")
                yield Button("Start Both Deck", id="start_both", variant="primary")
            
            yield Button("Quit", id="quit_app")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        data = data_manager.load_data()
        
        if button_id == "quit_app":
            self.app.exit()
        elif button_id == "cancel_session":
            data_manager.clear_active_session(data)
            data_manager.save_data(data)
            self.app.switch_screen(MenuScreen()) # Refresh
        elif button_id == "resume_deck":
            self.app.switch_screen(FlashcardScreen())
        elif button_id.startswith("start_"):
            deck_type = button_id.split("_")[1].capitalize()
            chars = get_deck_chars(deck_type)
            random.shuffle(chars)
            data_manager.set_active_session(data, deck_type, chars)
            data_manager.save_data(data)
            self.app.switch_screen(FlashcardScreen())

class FlashcardScreen(Screen):
    BINDINGS = [
        Binding("escape", "back_to_menu", "Back to Menu"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id="flashcard-container"):
            yield Static("", id="deck-progress")
            yield Static("", id="character-display")
            yield Static("", id="winrate-display")
            
            with Horizontal(id="input-container"):
                yield Input(placeholder="Type romaji here...", id="answer-input")
            
            yield Label("", id="feedback-label")
        yield Footer()

    def on_mount(self) -> None:
        self.state = "waiting_for_input" # waiting_for_input, waiting_for_enter
        self.data = data_manager.load_data()
        self.session = data_manager.get_active_session(self.data)
        self.setup_card()

    def setup_card(self) -> None:
        if not self.session or not self.session["remaining"]:
            self.app.switch_screen(MenuScreen())
            return
            
        self.current_char = self.session["remaining"][0]
        self.deck_name = self.session["deck_name"]
        total_in_deck = len(get_deck_chars(self.deck_name))
        current_num = total_in_deck - len(self.session["remaining"]) + 1
        
        self.query_one("#deck-progress", Static).update(f"Deck: {self.deck_name} ({current_num}/{total_in_deck})")
        self.query_one("#character-display", Static).update(self.current_char)
        
        winrate = data_manager.get_winrate(self.data, self.current_char)
        self.query_one("#winrate-display", Static).update(f"Historical Winrate: {winrate}")
        
        self.query_one("#feedback-label", Label).update("")
        
        inp = self.query_one("#answer-input", Input)
        inp.value = ""
        inp.disabled = False
        inp.focus()
        self.state = "waiting_for_input"

    def process_answer(self, value: str) -> None:
        correct_romaji = get_answer(self.current_char)
        is_correct = (value.strip().lower() == correct_romaji)
        
        data_manager.update_stat(self.data, self.current_char, is_correct)
        data_manager.save_data(self.data)
        
        lbl = self.query_one("#feedback-label", Label)
        if is_correct:
            lbl.update("[green]Correct! Press Enter to continue.[/green]")
        else:
            lbl.update(f"[red]Incorrect.[/red] The correct romaji for {self.current_char} is [green]{correct_romaji}[/green]. Press Enter to continue.")
            
        self.query_one("#answer-input", Input).disabled = True
        self.state = "waiting_for_enter"

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if self.state == "waiting_for_input":
            if event.value.strip() == "":
                return
            self.process_answer(event.value)

    def on_key(self, event) -> None:
        if self.state == "waiting_for_enter" and event.key == "enter":
            self.session["remaining"].pop(0)
            data_manager.save_data(self.data)
            
            if not self.session["remaining"]:
                data_manager.clear_active_session(self.data)
                data_manager.save_data(self.data)
                self.app.switch_screen(MenuScreen())
            else:
                self.setup_card()

    def action_back_to_menu(self) -> None:
        self.app.switch_screen(MenuScreen())

class KanaApp(App):
    CSS = """
    Screen {
        align: center middle;
    }
    
    #menu-container {
        width: 60%;
        height: auto;
        align: center middle;
        padding: 2;
        border: solid green;
    }
    
    #title {
        text-align: center;
        text-style: bold;
        padding-bottom: 2;
        color: cyan;
    }
    
    Button {
        width: 100%;
        margin-bottom: 1;
    }
    
    #flashcard-container {
        width: 80%;
        height: auto;
        border: solid cyan;
        padding: 2;
        align: center middle;
    }
    
    #deck-progress {
        text-align: center;
        color: yellow;
    }
    
    #character-display {
        text-align: center;
        padding: 2 0;
        text-style: bold;
    }
    
    #winrate-display {
        text-align: center;
        color: gray;
        padding-bottom: 2;
    }
    
    #input-container {
        align: center top;
        height: 3;
    }
    
    #answer-input {
        width: 50%;
    }
    
    #feedback-label {
        text-align: center;
        padding-top: 2;
        height: 3;
    }
    """
    
    def on_mount(self) -> None:
        self.push_screen(MenuScreen())

if __name__ == "__main__":
    app = KanaApp()
    app.run()
