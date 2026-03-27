import random
import os
import sys

# Windows terminal ANSI escape support
os.system('')

# Colors
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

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

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    while True:
        clear_screen()
        print(f"{CYAN}{BOLD}=== Terminal Kana Flashcards ==={RESET}\n")
        print("1. Hiragana (104 characters)")
        print("2. Katakana (104 characters)")
        print("3. Both (208 characters)")
        print("4. Quit")
        print()
        
        choice = input(f"{YELLOW}Select an option (1-4): {RESET}").strip()
        
        target_dict = {}
        if choice == '1':
            target_dict = HIRAGANA.copy()
            deck_name = "Hiragana"
        elif choice == '2':
            target_dict = KATAKANA.copy()
            deck_name = "Katakana"
        elif choice == '3':
            target_dict = {**HIRAGANA, **KATAKANA}
            deck_name = "Hiragana & Katakana"
        elif choice == '4' or choice.lower() == 'quit':
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print(f"{RED}Invalid choice. Press Enter to try again.{RESET}")
            input()
            continue
            
        run_deck(target_dict, deck_name)

def run_deck(deck, deck_name):
    items = list(deck.items())
    random.shuffle(items)
    total = len(items)
    correct_count = 0
    incorrect_items = []

    for i, (char, romaji) in enumerate(items, 1):
        clear_screen()
        print(f"{CYAN}Deck: {deck_name}  |  Progress: {i}/{total}  |  Score: {correct_count}{RESET}\n")
        print(f"{BOLD}Character:{RESET}")
        print(f"\n      {char}\n")
        
        try:
            answer = input(f"{YELLOW}Romaji (or 'q' to quit): {RESET}").strip().lower()
        except KeyboardInterrupt:
            print("\nReturning to menu...")
            return

        if answer == 'q' or answer == 'quit':
            break
            
        if answer == romaji:
            print(f"\n{GREEN}{BOLD}Correct!{RESET}")
            correct_count += 1
        else:
            print(f"\n{RED}{BOLD}Incorrect!{RESET}")
            print(f"The correct romaji for {char} is {GREEN}'{romaji}'{RESET}")
            incorrect_items.append((char, romaji, answer))
            
        print("\nPress Enter to continue...")
        input()

    # Show summary
    clear_screen()
    print(f"{CYAN}{BOLD}=== Deck Complete ==={RESET}\n")
    print(f"Final Score: {correct_count} out of {i}")
    percentage = (correct_count / i) * 100 if i > 0 else 0
    print(f"Accuracy: {percentage:.1f}%\n")
    
    if incorrect_items:
        print(f"{YELLOW}Review Incorrect Answers:{RESET}")
        for char, romaji, user_ans in incorrect_items:
            print(f"  {char} -> {GREEN}{romaji}{RESET} (you answered: {RED}{user_ans}{RESET})")
            
    print(f"\n{YELLOW}Press Enter to return to the main menu.{RESET}")
    input()
    
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
