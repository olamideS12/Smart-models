import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN} Welcome to Sentiment {Style.RESET_ALL}")

name = input("Enter your name: ").strip()

history = []

while True:
    text = input(f"{Fore.GREEN} >> {Style.RESET_ALL}")

    if not text:
        continue

    if text.lower() == "exit":
        print(f"Goodbye!, Agent {name}")
        break
    if text.lower() == "reset":
        history.clear()
        print(f"{Fore.YELLOW} H istory clered! {Style.RESET_ALL}")
        continue

    if text.lower =="history":
        if not history:
            print("No history")
        else:
            for i,(msg,score,mood) in enumerate(history,1):
             print(f"{i}. {msg} | {mood}.")
        continue

    score = TextBlob(text).sentiment.polarity

    if score >0.25:
        mood,color,emoji = "Positive", Fore.GREEEN, "😊"
    elif  score < -0.25:
        mood,color,emoji = "Negative", Fore.RED, "😡"
    else:
        mood,color,emoji = "Neutral", Fore.YELLOW, "😐"

    history.append((text,score,mood))
    print(f"{color}{emoji} {mood} ({score:.2f}) {Style.RESET_ALL}")
