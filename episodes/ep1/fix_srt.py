#!/usr/bin/env python3
"""One-off helper to rebuild ep1.srt from paired EN/CN tracks."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from glossary import apply_glossary  # noqa: E402

SRT_PATH = Path(__file__).with_name("ep1.srt")


def parse_blocks(content: str) -> list[dict]:
    blocks = []
    for chunk in re.split(r"\n\n+", content.strip()):
        lines = chunk.split("\n")
        if len(lines) < 3:
            continue
        blocks.append(
            {
                "index": int(lines[0]),
                "time": lines[1],
                "text": "\n".join(lines[2:]),
            }
        )
    return blocks


def apply_rules(text: str, rules: list[tuple[str, str]]) -> str:
    for old, new in rules:
        text = text.replace(old, new)
    return text


EN_RULES: list[tuple[str, str]] = [
    ("Alan and Bryan", "Allen and Brian"),
    ("Alan", "Allen"),
    ("Bryan", "Brian"),
    ("Investment of old wine dishes", "Old Chive Speculation Diary"),
    ("Speculative Day OK", "Speculation Diary"),
    ("Love me and uh", "I'm Allen, uh,"),
    ("Meigu", "US stocks"),
    ("Peng Dan", "the pandemic"),
    ("internal medicine department", "the A-share market"),
    ("a share from 0124 to 161664", "A shares from the 6124 top to the abyss"),
    ("I am 08", "I started in '08"),
    ("lion cycle", "bear market cycle"),
    ("Etaifang", "Ethereum"),
    ("b coupons", "crypto"),
    ("b circle", "crypto"),
    ("emperor of NVD", "NVDA"),
    ("NV points", "NVDA"),
    ("passage of a 4-year cycle", "bull leg of the 4-year cycle"),
    ("placed deep", "buy the dip"),
    ("positioned in depth", "buy the dip"),
    ("back to bread", "back to Brian"),
    ("bear things", "bear markets"),
    ("old chives", "old chives"),
    ("mint channel", "this channel"),
    ("real period", "authenticity"),
    ("One of our WL", "One of our vlogs"),
    ("80th anniversary", "80 years old"),
    ("mayor is the father", "market go up or down"),
    ("Tomorrow is the lion", "Tomorrow's a bear market"),
    ("tyconic analyst", "technical analysis (TA)"),
    ("psych rate", "market psychology"),
    ("critical level of maintaining yourself", "intellectual honesty"),
    ("old leeks", "old chives"),
    ("old leek", "old chive"),
    ("eyebrow bone", "US stock"),
    ("buffett", "Buffett"),
    ("Casious arc arc ARC real estate RKK RK correct", "Bridgewater, ARK, and the like"),
    ("traitors", "Treasuries"),
    ("This medicine is about", "The 10-year yield is about"),
    ("The sky is written as three 4.89.", "It's quoted around 4.89."),
    ("Treacher", "Treasury"),
    ("proactive complaint machines", "active fund managers"),
    ("Securities Supervision Commission", "SEC"),
    ("squeeze", "gamma squeezes"),
    ("mayor", "market"),
    ("buys a low and sells the sells a hot 这是我", "buy low, sell high—that's"),
    ("Is our eye", "our goal"),
    ("times the mark", "timing the market"),
    ("turn the bed", "get whipsawed"),
    ("Long-term city", "long-term hold"),
    ("my b b y s p y I put it on 10 sides", "my SPY, I hold it for ten years"),
    ("Barr Street", "Wall Street"),
    ("warm heart", "nearing retirement"),
    ("play k without being greedy", "sit out the trading game"),
    ("buy a stick and get a free SPI", "buy bonds and SPY and forget it"),
    ("children's festivals", "risk"),
    ("shared square", "screen share"),
    ("Let's sing 500 first", "Let's look at the S&P 500 first"),
    ("Brother Tao", "Fair pushback"),
    ("Sun Yaowu has always represented", "we only speak for ourselves"),
    ("midline chart", "weekly chart"),
    ("2022 order MAG", "2022 bear-market low through MAG7"),
    ("2020 order MAG", "2020 crash low through MAG7"),
    ("tomato broadcast by the American League director", "Fed hiking wedge on the chart"),
    ("American League main added drama", "Fed tightening"),
    ("early tart", "Early Warning"),
    ("early Cano", "Early Warning"),
    ("500 years 5 years", "five-year"),
    ("five-year military line", "five-year moving average"),
    ("five-year gold thread", "five-year moving average"),
    ("five-year gold line", "five-year moving average"),
    ("Fifinaci", "Fibonacci"),
    ("Fifinach", "Fibonacci"),
    ("undergraduate question", "Ben Carlson"),
    ("fintac", "fintech"),
    ("square people", "financial TV"),
    ("thread breaks", "threadbare"),
    ("extended three times", "three hikes projected"),
    ("tires", "tariffs"),
    ("Is to iran", "It's Iran-related"),
    ("in FR deceleration", "infrastructure deceleration"),
    ("in CBS", "in capex"),
    ("old version", "S&P"),
    ("wired Ana", "wildcard"),
    ("Gayman's thinker", "Goldman's framework"),
    ("b method", "V-shaped rally"),
    ("RS doesn't have any PR benefits", "There isn't much bullish catalyst left"),
    ("drop to thousand three", "drop to 6,300"),
    ("fell to 1,300", "fall to 6,300"),
    ("Riseson expectation", "Santa Claus rally expectation"),
    ("twisting string", "liquidity"),
    ("Zhou Xie", "weekly candle"),
    ("insidious one", "this sneaky"),
    ("five-year positive five-year military line", "five-year moving average"),
    ("Moore's Ditch", "guessing blindly"),
    ("fall off 9,300", "break below 6,300"),
    ("non-neo-canonical LED market", "non-linear sell-off"),
    ("ascending fact", "harsh reality"),
    ("Marco", "macro"),
    ("Qiansan can't stop at all", "won't stop at a 20% drop"),
    ("b d c", "BTC"),
    ("BDC", "BTC"),
    ("Coco Can", "we could"),
    ("Mike Sao", "Meta"),
    ("Yin Weida", "Nvidia"),
    ("AMP", "Amazon"),
    ("A Hardened Investment Package for AI", "capex plans for AI"),
    ("his flow", "his cash flow"),
    ("red side of the time", "macro backdrop"),
    ("Hey, lover", "Allen,"),
    ("bigger than buddha", "let's get into it"),
    ("logs of these Internet celebrities", "logs from other creators"),
    ("Why is it because of this fear", "Mostly because of trauma"),
    ("fear of fear sequelae", "PTSD from A-shares"),
    ("Tan Daming was at home", "during COVID I was working from home"),
    ("But for 20 years, during COVID I was working from home", "But since 2020, during COVID, I've mostly been at home"),
    ("They all work from home, so they have more time", "working from home, so I had more time"),
    ("Then get involved in US stocks?", "and that's when I got into US stocks"),
    ("1,000 yuan", "a thousand dollars"),
    ("more than 1,000 yuan", "over a thousand dollars"),
    ("I was 20 at the time last year", "I was already deep in stocks last year"),
    ("2025 was 3 minutes", "that was 2025, right?"),
    ("25年是吧2025年当时3分钟", "25年是吧，2025年"),
    ("当时3分钟", ""),
    ("3 hours a day watching the news", "three hours a day on news"),
    ("debt", "bonds"),
    ("stick of Treacher", "Treasury"),
    ("national debt", "Treasuries"),
    ("heavy metals precious metals", "gold and other commodities"),
    ("elimination", "chasing rallies"),
    ("rebound barriers", "investment advice"),
    ("ment channel", "channel"),
    ("lover", "Allen"),
    ("100 million to about 6,3006,0002", "roughly 6,200–6,300"),
    ("Undergraduate question too", "Ben Carlson, too"),
    ("You can even short in form, right?", "you can even short tactically, right?"),
    ("It will be more than 100 million to about 6,3006,0002 next year", "it drifts up toward roughly 6,200–6,300 next year"),
]

# Hand-tuned English lines where MT is unusable (index 1-based, first 742 cues)
EN_OVERRIDES: dict[int, str] = {
    1: "Ah, we're live—we're good.",
    2: "Welcome to our new channel.",
    3: "It's called Allen and Brian",
    4: "Old Chive Speculation Diary.",
    5: "That's the name—OK.",
    6: "First things first—",
    7: "less chit-chat.",
    8: "Let's have Allen introduce himself.",
    9: "I'm Allen, uh,",
    10: "I got into US stocks",
    11: "starting around the pandemic—COVID,",
    12: "roughly 2020.",
    13: "Honestly I'd traded A-shares a lot before that.",
    14: "I started back in '08—",
    15: "entered the A-share market around '06 right after college,",
    16: "fresh out of school,",
    17: "lived through A-shares from the 6124 top straight into the long bear,",
    18: "and it never really came back for me, right?",
    19: "I've actually been in the US since 2011,",
    20: "came to America in 2011,",
    21: "studying and working here the whole time.",
    22: "But I didn't touch US stocks for years",
    23: "mostly because of trauma—",
    24: "PTSD from A-shares,",
    25: "those scars kept me away,",
    68: "but at least you can buy the dip.",
    71: "Back to Brian.",
    72: "OK, quick intro on my side—",
    75: "I'm about Allen's age;",
    76: "I've been through plenty of bear markets too.",
    77: "Personally,",
    78: "I first touched Bitcoin in 2013—",
    79: "first buy was around eleven hundred dollars,",
    81: "paid a ton of tuition along the way—",
    82: "maybe we'll unpack that in another episode.",
    86: "Painful lessons—also an old chive,",
    87: "cut by the market again and again,",
    88: "and by my own greed.",
    90: "Getting to know Allen",
    91: "I felt",
    92: "chatting with him inspired me,",
    93: "so",
    94: "I asked him to do this show together.",
    95: "Partly to leave a record,",
    96: "share what we learn,",
    97: "and honestly a selfish reason:",
    98: "force myself to",
    99: "talk with Allen regularly and learn.",
    100: "That's my simple motivation.",
    103: "For episode one we asked Allen",
    104: "I'd call him 'Teacher Allen'",
    105: "but he insists it's just Allen—",
    107: "so let's have him walk through the market outlook.",
    110: "Allen, take it away.",
    111: "Let's dig into",
    112: "what this market looks like,",
    115: "and why we started this channel.",
    116: "We want to be real—",
    117: "not daily hot takes.",
    119: "Plenty of channels say 'it ripped today.'",
    121: "I spend ~3 hours a day on news",
    122: "and other creators' notes.",
    123: "They're good at compressing the day—",
    126: "I'll even shout out other channels here",
    127: "because I learn from them too.",
    135: "So why this channel?",
    136: "It's a journal—",
    137: "one of our logs,",
    138: "a vlog for our future selves.",
    152: "Say whether the market goes up or down tomorrow—",
    158: "More important is understanding why.",
    164: "Too many talking heads chase yesterday's move.",
    167: "Tomorrow isn't automatically a bear market.",
    169: "Markets follow internal logic.",
    170: "Whether you trade US stocks",
    171: "off valuation,",
    172: "or charts,",
    173: "you need a ruler—",
    176: "not random vibes.",
    179: "We focus on being real:",
    180: "what we see, we explain.",
    183: "We won't flip-flop for clicks.",
    185: "We can be wrong—",
    188: "but we'll adapt when facts change.",
    196: "We won't brag;",
    197: "we share lived experience.",
    202: "Why 'old chives'?",
    203: "We've paid tuition for years—",
    206: "Everyone ends up paying the market.",
    209: "Institutions too—not just retail.",
    224: "Brian and I are both old chives.",
    225: "Why 'speculation'?",
    227: "Today's US market—",
    228: "Bitcoin, gold, whatever—",
    233: "it's mostly speculation, not 'investing.'",
    234: "Investing is Buffett drinking Coke for decades;",
    242: "Buy this month, sell next—that's speculation.",
    294: "How to buy low and sell high—",
    297: "We try to time the market",
    298: "even though it's brutal.",
    301: "Maybe half the time it works;",
    302: "often you miss the whole move or get whipsawed.",
    309: "Unless you have eight-figure wealth",
    315: "classic 60/40 bonds and SPY,",
    326: "We're smaller, so we trade tactically—",
    332: "Higher return, higher risk.",
    333: "This channel isn't investment advice;",
    341: "P&L is yours, not ours.",
    348: "Let's review the screen share.",
    350: "I'll walk through charts.",
    352: "Let's start with the S&P 500—",
    366: "This is the S&P 500 weekly.",
    742: "I can roll straight into recording episode two.",
}


def fix_chinese(text: str) -> str:
    text = apply_glossary(text)
    text = apply_rules(text, CN_RULES_LEGACY)
    return text.replace("managerr", "manager").strip()


CN_RULES_LEGACY: list[tuple[str, str]] = [
    # Prefer editing episodes/glossary.py for new fixes.
]


def fix_english(text: str, cue: int, chinese: str) -> str:
    if cue in EN_OVERRIDES:
        return EN_OVERRIDES[cue]
    text = apply_rules(text, EN_RULES)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def format_block(cue: int, time: str, chinese: str, english: str) -> str:
    lines = [str(cue), time]
    if chinese:
        lines.append(chinese)
    if english and english != chinese:
        lines.append(english)
    return "\n".join(lines)


def main() -> None:
    content = SRT_PATH.read_text(encoding="utf-8")
    blocks = parse_blocks(content)
    half = len(blocks) // 2
    en_blocks = blocks[:half]
    cn_blocks = blocks[half:]

    out: list[str] = []
    for i, (en, cn) in enumerate(zip(en_blocks, cn_blocks), start=1):
        if en["time"] != cn["time"]:
            print(f"Warning: time mismatch at cue {i}")
        cn_text = fix_chinese(cn["text"])
        en_text = fix_english(en["text"], i, cn_text)
        out.append(format_block(i, en["time"], cn_text, en_text))

    SRT_PATH.write_text("\n\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {len(out)} bilingual cues to {SRT_PATH}")


if __name__ == "__main__":
    main()