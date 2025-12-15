"""Synthetic dataset generator for AI/Human text classification."""
from __future__ import annotations

import random
from typing import List, Tuple


def _expand_with_variations(base_sentences: List[str], tails: List[str], n_samples: int) -> List[str]:
    samples: List[str] = []
    for i in range(n_samples):
        base = base_sentences[i % len(base_sentences)]
        tail = tails[i % len(tails)]
        samples.append(f"{base} {tail}".strip())
    return samples


def load_dataset(n_per_class: int = 120, seed: int = 42) -> Tuple[List[str], List[int]]:
    """Return texts and binary labels (1 = AI-like, 0 = human-like).

    Generates at least 200 samples (default 120 per class).
    """
    random.seed(seed)

    ai_base = [
        "In conclusion, the integration of advanced analytics demonstrates a transformative potential across multiple verticals",
        "Therefore, it is evident that scalable architectures enable robust performance under diverse operational constraints",
        "Furthermore, the framework facilitates end-to-end orchestration, providing a cohesive experience throughout the lifecycle",
        "However, the proposed roadmap remains contingent upon stakeholder alignment and rigorous validation",
        "This paragraph maintains a consistent tone, enumerates benefits systematically, and transitions smoothly between abstract concepts",
        "The system leverages iterative refinement, ensuring alignment with strategic objectives and optimizing resource allocation",
        "Moreover, the unified platform ensures interoperability while reducing operational overhead across teams",
        "Consequently, we observe a compelling narrative that underscores the inevitability of digital evolution",
        "The analysis reveals recurring patterns, indicating that the methodology is both scalable and repeatable",
        "As a result, the initiative illustrates measurable impact on efficiency, reliability, and user satisfaction",
    ]
    ai_tails = [
        "therefore the organization achieves measurable uplift.",
        "however continuous monitoring is required to sustain quality.",
        "in conclusion the approach is robust and future-proof.",
        "moreover it highlights cross-functional alignment and governance.",
        "thus the benefits compound across subsequent iterations.",
        "as a result teams can deliver predictable outcomes.",
        "furthermore standardized templates accelerate adoption.",
        "in summary the strategy minimizes risk while maximizing output.",
        "therefore it substantiates the investment rationale.",
        "however the dependency matrix must remain transparent.",
    ]

    human_base = [
        "昨天趕車差點遲到，司機還反過來跟我們說慢慢來",
        "咖啡倒在鍵盤上，急救了半小時還是有幾個按鍵壞掉",
        "朋友突然 rickroll 我，結果大家笑到停不下來",
        "買菜被老闆多找零，我回去還給他，順便多送我一把蔥",
        "下午肚子咕嚕叫，結果開會到一半被同事聽到超糗",
        "早上下雨沒帶傘，只好用外套頂著跑，鞋子全濕",
        "昨天打遊戲連輸五場，直接心態爆炸，決定先去睡覺",
        "晚餐煮麵忘記關火，鍋子差點燒乾，整間宿舍都是味道",
        "同學打字超多錯字，還說那是他的個人風格哈哈",
        "排隊買飲料等了二十分鐘，結果前面的人換單三次",
    ]
    human_tails = [
        "真的有夠崩潰QQ",
        "心情上上下下，不過也只能笑笑",
        "整個人瞬間醒來，然後就覺得好餓",
        "結果回家才發現手機沒充電，超煩",
        "有人在旁邊說不要緊張，可是我已經汗流浹背",
        "還好朋友借我外套，不然應該感冒了",
        "隔壁桌的小孩一直哭，爸媽看起來比我還累",
        "我打字狂出錯，被同事調侃是不是太想下班",
        "回家路上聽到街頭藝人唱歌，心情突然好很多",
        "最後還是點了杯珍奶安慰自己，熱量就先別想了",
    ]

    ai_samples = _expand_with_variations(ai_base, ai_tails, n_per_class)
    human_samples = _expand_with_variations(human_base, human_tails, n_per_class)

    texts = ai_samples + human_samples
    labels = [1] * len(ai_samples) + [0] * len(human_samples)
    return texts, labels
