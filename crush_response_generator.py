def analyze_crush_message(message):
    """Analyze the crush's message and return a response."""
    msg = message.lower()

    if "hey" in msg:
        return "😳 They responded. It’s a start."
    elif "sorry" in msg:
        return "💔 It's not looking good, champ."
    elif "wyd" in msg:
        return "👀 Oho! Interest detected."
    elif "seen" in msg or msg.strip() == "":
        return "💀 Left you on read. Tragic."
    else:
        return "🤔 Hmm… could go either way. Stay hopeful!"

def main():
    print("💌 Welcome to Crush Response Generator! 💌")
    while True:
        user_msg = input("\nYou texted your crush. They reply: ")
        response = analyze_crush_message(user_msg)
        print("Crush says:", response)

        again = input("\nWant to check another reply? (yes/no): ").lower()
        if again != "yes":
            print("Alright, good luck out there! 🍀")
            break

if __name__ == "__main__":
    main()
