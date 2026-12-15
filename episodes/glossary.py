"""
Channel-wide subtitle corrections (Allen & Brian / 老韭菜投机日记).

Learned from ep1 manual review + Whisper ASR fixes. Applied in:
  - episodes/ep1/fix_srt.py (via apply_glossary)
  - scripts/rebuild_srt_from_asr.py
  - scripts/transcribe.py (WHISPER_INITIAL_PROMPT)

Rules are longest-match-first. After manual edits to ep1.srt, add recurring fixes here.
"""
from __future__ import annotations

# Longer phrases first (apply_glossary sorts by length).
CHANNEL_CORRECTIONS: list[tuple[str, str]] = [
    # Names & channel
    ("Alan and Bryan", "Allen and Brian"),
    ("Alan & Brian", "Allen and Brian"),
    ("Alan", "Allen"),
    ("叫哎我们的频道名字叫Allen and Brian", "我们的频道名字叫 Allen and Brian"),
    ("老酒菜", "老韭菜"),
    ("老韭菜们的投机日记", "老韭菜投机日记"),
    ("投机日制", "投机日记"),
    ("投机日记OK", "日记，OK"),
    ("好好的研究了一下", "好好研究了一下"),
    ("币圈这个。", "币圈 MV 无所谓。"),
    ("我的manage跟我", "我的 manager 跟我"),
    ("对,我是Alan", "对，我是 Allen"),
    ("对 我是Allen", "对，我是 Allen"),
    ("对我是爱了", "对，我是 Allen"),
    ("刚才我跟Allen年纪差不多", "我跟Allen年纪差不多"),
    ("艾伦", "Allen"),
    ("认识了Allen", "认识了Allen"),
    ("爱人", "Allen"),
    # Pandemic / A-shares
    ("彭丹那", "pandemic 那会儿"),
    ("从从崩盘那会儿", "pandemic 那会儿"),
    ("美谷", "美股"),
    ("美美股", "美股"),
    ("眉骨", "美股"),
    ("a股内科", "A股市场"),
    ("A股那一科", "A股市场"),
    ("A股那一课", "A股市场"),
    ("从204到164", "从 6124 到 1664"),
    ("从124到164", "从 6124 到 1664"),
    ("0124到161664", "6124 一路跌到 1664"),
    ("美股重来", "美股来了"),
    # Crypto / NVDA
    ("乙太坊", "以太坊"),
    ("b券", "币圈"),
    ("流逝中", "牛市中"),
    ("周期的流逝中", "周期的牛市中"),
    ("掰得低", "buy the dip"),
    ("但至少可以摆的deep", "但至少可以 buy the dip"),
    ("但至少可以把仓位摆深一点", "但至少可以 buy the dip"),
    ("NVD的这项皇", "NVDA"),
    ("NV点", "NVDA"),
    ("JSON HUANG", "黄仁勋"),
    ("NVIDIA的JSON HUANG", "NVDA，黄仁勋"),
    ("雄狮", "熊市"),
    ("熊事", "熊市"),
    ("熊市中期", "熊市周期"),
    # Idioms / speech
    ("比佛大", "笔伐吧"),
    ("比佛这个讲", "笔伐着讲"),
    ("薄荷频道", "本频道"),
    ("真实期", "真实系"),
    ("明天市长是爹", "明天是涨是跌"),
    ("未来市长是爹", "未来是涨是跌"),
    ("就是说明天市场是跌", "就是说明天是涨是跌"),
    ("或者未来市场是跌", "或者未来是涨是跌"),
    ("市长", "市场"),
    ("因为他们能给我一个浓缩的经典", "因为他们能给我一个浓缩的精简版"),
    ("我们看到为什么我们会想进来", "我们看到为什么我们会讲清楚"),
    ("我们会pilot", "我们会pivot"),
    ("我们不会train you", "我们不会吹牛"),
    ("因为所有的人 所有的机构也是韭菜", "因为所有的人 所有的机构 韭菜们"),
    ("通贤", "风险"),
    ("老队", "老对"),
    ("分要", "分享"),
    ("翻转了", "翻船了"),
    ("翻床", "翻车"),
    # Investing English
    ("buy the dip", "buy the dip"),
    ("Trigery bond", "Treasury bond"),
    ("10年bond的这个要的大概是4289", "10年bond的这个要的大概是4.89"),
    ("今天写了这样的4289", "今天写了这样的4.89"),
    ("华尔街就涨60%的bond", "华尔街就讲60%的bond"),
    ("买标普外", "买标普500"),
    ("长期投资者说我这个买标普外", "长期投资者说我这个买标普500"),
    ("您可以不用谈这个market", "您可以不用timing这个market"),
    ("稳定能量", "稳定增长"),
    ("bonds和SPI", "bonds和SPY"),
    ("棒送SPI", "买 SPY"),
    ("全是Squiz", "全是Squeeze"),
    ("squeeze", "Squeeze"),
    ("timing the market", "timing the market"),
    # People / funds
    ("Cassie Woods", "Cassie Woods（木头姐）"),
    ("Casious arc arc ARC房ARC房地产RKK RK答对", "Cathie Wood（木头姐）、ARK 等"),
    ("Ben Cohen", "Ben Cowen"),
    ("本科问题", "Ben Cowen"),
    ("本科问", "Ben Cowen"),
    ("Ben Carlson", "Ben Cowen"),  # ep1 chart comparison speaker
    # Macro / policy (ep1 manual: 2018 vs today)
    ("跟贸易冲突的战争", "跟阿富汗的战争"),
    ("不是对贸易冲突", "不是对阿富汗"),
    ("对中国的Hire", "对中国的Tariff（关税战）"),
    ("循环阶段", "循环借贷"),
    ("投资有可能回来", "投资有可能收不回来"),
    ("美联储减价图", "美联储点阵图"),
    ("本联储", "美联储"),
    ("Worth的情况是说", "Worse更坏的情况是说"),
    ("标股版", "标普500"),
    ("标古版", "标普500"),
    ("标在q负", "标普转负"),
    # Chart / TA (ep1)
    ("美联储加息导致的形势", "美联储加息导致的熊市"),
    ("2022年的形势", "2022年的熊市"),
    ("我再下一下另外", "我再Share一下另外"),
    ("局黄线呢", "橘黄线呢"),
    ("五百枚", "五MA"),
    ("五年的评级成本", "五年的平均成本"),
    ("你看这个页里", "你看这个yearly"),
    ("这个五年期间", "这个五年均线"),
    ("五年军线", "五年均线"),
    ("五年金线", "五年均线"),
    ("五千七百日", "五千七百点"),
    ("五千七百四十多年", "五千七百四十多点"),
    ("明年大概会到六六千三六千四", "明年大概会到六千三六千四"),
    ("会收割性就是说", "会收颗星就是说"),
    ("如果是高位收心", "如果是高位收星"),
    ("又远05年均线", "又远离5年均线"),
    ("飞飞曼基数链", "Fibonacci数列"),
    ("Fibonacci数列来衡量这颗周线,正好达到了0.618", "Fibonacci数列来衡量这颗周线,正好打到了0.618"),
    ("违反的可能", "V反的可能"),
    ("甚至违反的可能", "甚至V反的可能"),
    ("你说它要来个bifid", "你说它要来个V反"),
    ("b法", "V反"),
    ("跌破632去下去", "跌破6329去下去"),
    ("就是扫这个地点", "就是扫这个低点"),
    ("这个地点", "这个低点"),  # chart context in ep1
    ("6300年", "6300点"),
    ("明年会以上1到", "明年会以上移到"),
    ("7844到9300", "7844到6300"),
    ("我们肯定会跌拖", "我们肯定会跌破6300"),
    ("markle", "macro"),
    ("Markle", "macro"),
    ("Marco", "macro"),
    ("given the mark", "given the macro"),
    ("公积的好处", "宏观的好处"),
    ("公关的好处", "宏观的好处"),
    ("费力能碰这个线", "也未必能碰这个线"),
    ("口红国面", "宏观面"),
    ("红国面", "宏观面"),
    ("红光面", "宏观面"),
    ("总统考虑", "综合考虑"),
    ("可以考虑 没问题", "可以横 没问题"),
    ("大概是这个状", "大概是这个状况"),
    ("一口咬地", "一口咬定"),
    ("BTC有自己的进行规律", "BTC有自己的运行规律"),
    ("可以简单两期", "可以剪成两期"),
    ("对AI的英伟达投资", "对AI的Infra投资"),
    ("像AMT", "像AMZN"),
    ("以及AI的CBS", "以及AI的CDS（Credit Default Swap）"),
    ("AI的in CBS", "AI的CDS"),
    # WAL / vlog in-joke (ep1)
    ("我们的一个WL", "我们的一个 WAL（数据库的一个概念Write-Ahead Logging）"),
    ("我们的一个 vlog", "我们的一个 WAL（数据库的一个概念Write-Ahead Logging）"),
    # Misc ASR junk
    ("放d d啊", ""),
    ("当高啲诶送边个歌", ""),
    ("psych rate", "market cycle"),
    ("tyconic analyst", "technical analyst"),
    ("traitors", "Treasuries"),
    ("tragger", "Treasury"),
    ("Treacher", "Treasury"),
    ("投诉机器", "主动型基金"),
    ("share square", "screen share"),
    ("唱个500", "看标普500"),
    ("孙耀武一直代表", "只能代表自己"),
    ("盘单MAG", "波段低点 MAG7"),
    ("美联主加戏", "美联储加息"),
    ("fintac", "fintech"),
    ("加薪", "加息"),
    ("b d c", "BTC"),
    ("BDC", "BTC"),
    ("back to bread", "回到 Brian"),
    ("80周年纪", "80周岁"),
    ("度点", "笃定点"),
    ("憨薄", "臣服"),
    ("消的害", "高卖低买的害处"),
    ("童节", "风险"),
    ("涛哥", "讨个"),
    ("最牛逼", "厉害"),
    ("标的也是那么耶吗meter", "也是泥潭"),
    ("square people", "Squawk Box"),
    ("污", "无"),
    ("沃尔斯", "Wall Street"),
    ("迈克萨奥", "Meta"),
    ("殷伟达", "英伟达"),
    ("硬化投资包", "资本开支"),
    ("营收运算", "营收预测"),
    ("开flow", "现金流"),
    ("千三", "六千三"),
    ("wire Ana", "wildcard"),
    ("Gayman", "Goldman"),
    ("扭听弦", "流动性"),
    ("菲菲纳希", "斐波那契"),
    ("周邪", "周线"),
    ("阴险", "阴线"),
    ("摩尔沟", "盲摸"),
    ("跌脱9,300", "跌穿6,300"),
    ("定权", "定价"),
    ("谭大明", "疫情那几年"),
    ("20一年都是", "2020年开始都是"),
    ("长期同城", "长期持有"),
    ("巴尔街", "华尔街"),
    ("玩k", "玩股"),
    ("暖心", "年迈"),
    ("他说跌到到1,300", "他说跌到 6,300"),
    # Ep2 recurring (phrase-level; do not scale bare numbers)
    ("PySqBottom", "Pi Cycle Bottom"),
    ("Autumn Price", "Bottom Price"),
    ("balanced price", "balance price"),
    ("FTS爆雷", "FTX爆雷"),
    ("四天周期", "四年周期"),
    ("三天周期是三天熊市一年牛市", "四年周期是三年熊市一年牛市"),
    ("比特币有三天周期", "比特币有四年周期"),
    ("每个Meter每个Lightyear", "每个 mid-term 和 mid-late year"),
    ("扫一下忙", "扫一下盲"),
    ("不要扫忙", "不要扫盲"),
    ("我就比较诺观讲", "我就比较乐观讲"),
    ("死差", "死叉"),
    # Ep3 tickers and terms. Do not replace bare "MSR": it sits inside "MSTR".
    ("MSTR被提出了MICI这个指数", "MSTR被剔出了MSCI这个指数"),
    ("这个Porsche也有两倍的", "这个 ProShares 也有两倍的"),
    ("千分之二来五", "千分之二点五"),
    ("founding fish", "funding fee"),
    ("founding fee", "funding fee"),
    ("塞了是个骗子", "Saylor是个骗子"),
    ("塞了曾经讲过", "Saylor曾经讲过"),
    ("拙价", "折价"),
    ("MNSTR", "MSTR"),
    ("MSDL", "MSTR"),
    ("MSDR", "MSTR"),
    ("MSCR", "MSTR"),
    ("MHDR", "MSTR"),
    ("MHCR", "MSTR"),
    ("MSTL", "MSTR"),
    ("MICR", "MSTR"),
    # Ep4
    ("老韭菜们的投机日志", "老韭菜投机日记"),
    ("Santa Ready", "Santa Rally"),
    ("disclamer", "disclaimer"),
    ("顶背力", "顶背离"),
    ("天使地利人和", "天时地利人和"),
    ("Dixie", "DXY"),
    ("飞波大气", "斐波那契"),
    ("菲布纳企业", "斐波那契"),
    ("大音线", "大阴线"),
    ("下半眼", "下半沿"),
    ("微型反转", "V型反转"),
    ("微反", "V反"),
    ("Permanentable", "Permanent Bull"),
    ("Bankoan", "Ben Cowen"),
    ("Amedia", "NVIDIA"),
    ("这个RA就没有", "这个RSI就没有"),
    ("但是RA才", "但是RSI才"),
]

WHISPER_INITIAL_PROMPT = (
    "Allen and Brian，老韭菜投机日记。美股，标普500，比特币，以太坊，"
    "NVDA，黄仁勋，美联储，点阵图，Treasury，SPY，60/40，"
    "timing the market，buy the dip，pandemic，COVID，"
    "牛市，熊市，Ben Cowen，Cathie Wood，木头姐，Fibonacci，"
    "宏观 macro，V反，收十字星，五年均线，Write-Ahead Logging WAL。"
    "四年周期，三年熊市一年牛市，CVDD，balance price，realized price，"
    "Pi Cycle Bottom，死叉，BITBO，Magnificent 7，recession，Sahm Rule，"
    "MSTR，MicroStrategy，mNAV，MSCI，Saylor，STRC，STRK，STRD，"
    "ProShares，FBTC，funding fee，折价，ETF，永续合约，杠杆，"
    "DXY，XAU，gold，Santa Rally，斐波那契，RSI，MA400。"
)


def apply_glossary(text: str, rules: list[tuple[str, str]] | None = None) -> str:
    rules = rules or CHANNEL_CORRECTIONS
    ordered = sorted(rules, key=lambda p: len(p[0]), reverse=True)
    for old, new in ordered:
        if not old or old == new:
            continue
        # "大概是这个状" → "大概是这个状况" must not turn an existing 状况 into 状况况.
        if old in new:
            token = "\ue000"
            text = text.replace(new, token)
            text = text.replace(old, new)
            text = text.replace(token, new)
        else:
            text = text.replace(old, new)
    return text