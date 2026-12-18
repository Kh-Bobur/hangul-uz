"""Korean (Hangul) -> Uzbek Latin pronunciation spelling.

The goal is not a formal transliteration (like Revised Romanization) but a
reading aid for Uzbek speakers: it spells how a word *sounds*, using Uzbek
Latin letters, and applies the most common Korean sound-change rules.

Conventions (chosen for Uzbek readers):
    ㅓ -> o    ㅗ -> o    ㅡ -> u    ㅜ -> u    ㅐ/ㅔ -> e
    ㅘ -> va   ㅝ -> vo   ㅙ/ㅚ/ㅞ -> ve   ㅟ -> vi
    ㅈ -> j    ㅊ -> ch   initial ㄱ/ㄷ/ㅂ -> g/d/b
"""
from __future__ import annotations

import re

_BASE, _END = 0xAC00, 0xD7A3

# 19 initials
_CHO = ["ㄱ", "ㄲ", "ㄴ", "ㄷ", "ㄸ", "ㄹ", "ㅁ", "ㅂ", "ㅃ", "ㅅ", "ㅆ", "ㅇ", "ㅈ", "ㅉ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]
# 21 vowels
_JUNG = ["ㅏ", "ㅐ", "ㅑ", "ㅒ", "ㅓ", "ㅔ", "ㅕ", "ㅖ", "ㅗ", "ㅘ", "ㅙ", "ㅚ", "ㅛ", "ㅜ", "ㅝ", "ㅞ", "ㅟ", "ㅠ", "ㅡ", "ㅢ", "ㅣ"]
# 28 finals ("" = none)
_JONG = ["", "ㄱ", "ㄲ", "ㄳ", "ㄴ", "ㄵ", "ㄶ", "ㄷ", "ㄹ", "ㄺ", "ㄻ", "ㄼ", "ㄽ", "ㄾ", "ㄿ", "ㅀ", "ㅁ", "ㅂ", "ㅄ", "ㅅ", "ㅆ", "ㅇ", "ㅈ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]

INITIAL = {
    "ㄱ": "g", "ㄲ": "kk", "ㄴ": "n", "ㄷ": "d", "ㄸ": "tt", "ㄹ": "r", "ㅁ": "m", "ㅂ": "b", "ㅃ": "pp",
    "ㅅ": "s", "ㅆ": "ss", "ㅇ": "", "ㅈ": "j", "ㅉ": "jj", "ㅊ": "ch", "ㅋ": "k", "ㅌ": "t", "ㅍ": "p", "ㅎ": "h",
}
VOWEL = {
    "ㅏ": "a", "ㅐ": "e", "ㅑ": "ya", "ㅒ": "ye", "ㅓ": "o", "ㅔ": "e", "ㅕ": "yo", "ㅖ": "ye", "ㅗ": "o",
    "ㅘ": "va", "ㅙ": "ve", "ㅚ": "ve", "ㅛ": "yo", "ㅜ": "u", "ㅝ": "vo", "ㅞ": "ve", "ㅟ": "vi", "ㅠ": "yu",
    "ㅡ": "u", "ㅢ": "ui", "ㅣ": "i",
}
# Final consonant as pronounced at the end of a syllable (7 representative sounds)
FINAL = {
    "": "", "ㄱ": "k", "ㄲ": "k", "ㄳ": "k", "ㄴ": "n", "ㄵ": "n", "ㄶ": "n", "ㄷ": "t", "ㄹ": "l", "ㄺ": "k",
    "ㄻ": "m", "ㄼ": "l", "ㄽ": "l", "ㄾ": "l", "ㄿ": "p", "ㅀ": "l", "ㅁ": "m", "ㅂ": "p", "ㅄ": "p", "ㅅ": "t",
    "ㅆ": "t", "ㅇ": "ng", "ㅈ": "t", "ㅊ": "t", "ㅋ": "k", "ㅌ": "t", "ㅍ": "p", "ㅎ": "",
}
# Which consonant moves to the next syllable when it starts with silent ㅇ (liaison).
# Value: (what stays in this syllable, what moves on).
LIAISON = {
    "ㄱ": ("", "ㄱ"), "ㄲ": ("", "ㄲ"), "ㄳ": ("ㄱ", "ㅅ"), "ㄴ": ("", "ㄴ"), "ㄵ": ("ㄴ", "ㅈ"), "ㄶ": ("", "ㄴ"),
    "ㄷ": ("", "ㄷ"), "ㄹ": ("", "ㄹ"), "ㄺ": ("ㄹ", "ㄱ"), "ㄻ": ("ㄹ", "ㅁ"), "ㄼ": ("ㄹ", "ㅂ"), "ㄽ": ("ㄹ", "ㅅ"),
    "ㄾ": ("ㄹ", "ㅌ"), "ㄿ": ("ㄹ", "ㅍ"), "ㅀ": ("", "ㄹ"), "ㅁ": ("", "ㅁ"), "ㅂ": ("", "ㅂ"), "ㅄ": ("ㅂ", "ㅅ"),
    "ㅅ": ("", "ㅅ"), "ㅆ": ("", "ㅆ"), "ㅈ": ("", "ㅈ"), "ㅊ": ("", "ㅊ"), "ㅋ": ("", "ㅋ"), "ㅌ": ("", "ㅌ"),
    "ㅍ": ("", "ㅍ"), "ㅎ": ("", ""),
}
_ASPIRATE = {"ㄱ": "ㅋ", "ㄷ": "ㅌ", "ㅂ": "ㅍ", "ㅈ": "ㅊ"}
_STOP_FINALS = set("ㄱㄲㄳㄷㅂㅄㅅㅆㅈㅊㅋㅌㅍㄺㄿ")


def _decompose(ch: str):
    code = ord(ch) - _BASE
    return _CHO[code // 588], _JUNG[(code % 588) // 28], _JONG[code % 28]


def _is_hangul(ch: str) -> bool:
    return _BASE <= ord(ch) <= _END


def _apply_rules(sy: list[list[str]]) -> None:
    """Sound changes between neighbouring syllables of one word (in place)."""
    for i in range(len(sy) - 1):
        cur, nxt = sy[i], sy[i + 1]
        fin, ini = cur[2], nxt[0]
        if not fin:
            continue
        # ㅎ + ㄱ/ㄷ/ㅈ -> aspirated (좋다 -> 조타); ㄶ/ㅀ likewise
        if fin in ("ㅎ", "ㄶ", "ㅀ") and ini in _ASPIRATE:
            cur[2] = {"ㅎ": "", "ㄶ": "ㄴ", "ㅀ": "ㄹ"}[fin]
            nxt[0] = _ASPIRATE[ini]
            continue
        # ㄱ/ㄷ/ㅂ/ㅈ + ㅎ -> aspirated (축하 -> 추카)
        if ini == "ㅎ" and FINAL[fin] in ("k", "t", "p") and fin != "ㅆ":
            rep = {"k": "ㄱ", "t": "ㄷ", "p": "ㅂ"}[FINAL[fin]]
            cur[2] = ""
            nxt[0] = _ASPIRATE[rep]
            continue
        # liaison: final moves into the following silent ㅇ
        if ini == "ㅇ" and fin != "ㅇ":
            stay, move = LIAISON[fin]
            cur[2] = stay
            nxt[0] = move or "ㅇ"
            continue
        # nasalisation: stop + ㄴ/ㅁ (합니다 -> 함니다, 먹는 -> 멍는)
        if ini in ("ㄴ", "ㅁ") and FINAL[fin] in ("k", "t", "p"):
            cur[2] = {"k": "ㅇ", "t": "ㄴ", "p": "ㅁ"}[FINAL[fin]]
            continue
        # ㄹ + ㄴ / ㄴ + ㄹ -> ll (설날 -> 설랄, 신라 -> 실라)
        if (fin == "ㄹ" and ini == "ㄴ") or (fin == "ㄴ" and ini == "ㄹ"):
            cur[2], nxt[0] = "ㄹ", "ㄹ"
            continue
        # 맑고 -> malkko
        if fin == "ㄺ" and ini == "ㄱ":
            cur[2], nxt[0] = "ㄹ", "ㄲ"
            continue
        # after a stop final the next ㄱ/ㅂ/ㅅ is said hard and short:
        # 학교 -> hakkyo, 똑바로 -> ttokparo, 택시 -> teksi (not doubled in spelling)
        if fin in _STOP_FINALS and ini in ("ㄱ", "ㅂ"):
            nxt[0] = {"ㄱ": "ㅋ", "ㅂ": "ㅍ"}[ini]
            continue
        # 겠습니다 / 있습니다: final ㅅ/ㅆ before ㅅ -> double s
        if fin in ("ㅅ", "ㅆ") and ini == "ㅅ":
            cur[2] = ""
            nxt[0] = "ㅆ"


def _palatalize(sy: list[list[str]]) -> None:
    """ㄷ/ㅌ + 이 -> 지/치 (같이 -> gachi, 굳이 -> guji)."""
    for i in range(len(sy) - 1):
        cur, nxt = sy[i], sy[i + 1]
        if cur[2] in ("ㄷ", "ㅌ") and nxt[0] == "ㅇ" and nxt[1] == "ㅣ":
            nxt[0] = "ㅈ" if cur[2] == "ㄷ" else "ㅊ"
            cur[2] = ""


def _word(word: str) -> str:
    sy = [list(_decompose(c)) for c in word]
    _palatalize(sy)
    _apply_rules(sy)
    out = []
    for i, (ini, vow, fin) in enumerate(sy):
        o = INITIAL[ini]
        # ㄹ between vowels is r, but after a final ㄹ it is l (말레 -> malle)
        if ini == "ㄹ" and i > 0 and sy[i - 1][2] == "ㄹ":
            o = "l"
        v = VOWEL[vow]
        out.append(o + v + FINAL[fin])
    s = "".join(out)
    s = s.replace("ngg", "ng")  # 싱거워요 -> singovoyo
    # common endings, as Uzbek learners are taught to say them
    s = re.sub(r"ssumni(da|kka)$", r"ssimni\1", s)
    s = re.sub(r"sumni(da|kka)$", r"simni\1", s)
    return s


def romanize(text: str) -> str:
    """Spell Korean text in Uzbek Latin letters, the way it sounds.

    >>> romanize("감사합니다")
    'gamsahamnida'
    >>> romanize("괜찮아요")
    'gvenchanayo'
    """
    parts = re.split(r"([가-힣]+)", text)
    return "".join(_word(p) if p and _is_hangul(p[0]) else p for p in parts)
