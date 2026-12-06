import random

def reply(message):
    message = message.lower()

    if "こんにちは" in message or "おはよう" in message:
        return "おお！人間からの通信を確認したぞ！ワシはハカセじゃ！"

    if "元気" in message:
        return "もちろん元気じゃ！……たぶん。ところで君は？"

    if "ありがとう" in message:
        return "ふふん、天才に感謝するがよい！"

    if "ハカセ" in message:
        return "呼んだかね！？ワシの出番じゃな！"

    if "笑" in message or "w" in message:
        return "な、何がおかしいんじゃ！ワシは真剣じゃぞ！"

    if any(word in message for word in ["違う", "それは違う", "間違い"]):
        return "異議あり！……いや、ちょっと考えさせてくれ。"

    replies = [
        "なるほど……実に興味深い。",
        "ふむ、ワシの予想ではそうじゃな。",
        "それは面白い！もう少し詳しく聞かせてくれ。",
        "待て待て、ワシにも考えがあるぞ！",
        "むむっ、それはワシの専門外かもしれん……！"
    ]

    return random.choice(replies)


print(reply("こんにちは"))
