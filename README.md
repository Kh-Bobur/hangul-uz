# hangul-uz

**Korean pronunciation in Uzbek Latin letters, plus an open Korean–Uzbek word list.**

There are about 35 million Uzbek speakers, and tens of thousands of them go to Korea
every year to work or study. Almost every Korean textbook they can find explains
pronunciation in English or Russian. `hangul-uz` shows how Korean *sounds*, written
the way an Uzbek reader would read it.

```python
>>> from hangul_uz import romanize
>>> romanize("감사합니다")
'gamsahamnida'
>>> romanize("괜찮아요")
'gvenchanayo'
>>> romanize("알겠습니다")
'algessimnida'
>>> romanize("화장실 어디예요?")
'hvajangsil odiyeyo?'
```

## What it does

- Splits Hangul syllables into letters and spells them with Uzbek Latin
  (`ㅓ → o`, `ㅡ → u`, `ㅐ/ㅔ → e`, `ㅘ → va`, `ㅝ → vo`, `ㅈ → j`, `ㅊ → ch`).
- Applies the most common sound changes inside a word:
  - liaison (`음악 → umak`);
  - nasalisation (`합니다 → hamnida`, `먹는 → mongnun`);
  - `ㄹ`-assimilation (`설날 → sollal`);
  - aspiration with `ㅎ` (`축하 → chuka`, `좋다 → jota`);
  - palatalisation (`같이 → gachi`).
- Leaves non-Korean text (Latin, digits, punctuation) unchanged.

This is a **reading aid**, not an official transliteration. For place names and
passports use the Revised Romanization of Korean.

## Word list

`data/words.csv` (and `data/words.json`) holds 166 beginner (A1) words. Each one
has its Korean form, Uzbek reading, Uzbek meaning and topic. The topics cover
shopping, transport, the pharmacy, family, weather and more. The list comes from
the lessons of [Hana Korean](https://t.me/hanakoreanuz), a Korean course for
Uzbek speakers.

| korean | reading_uz | uzbek | topic |
|---|---|---|---|
| 우유 | uyu | sut | Alifbo |
| 약국 | yakguk | dorixona | Dorixona |

## Install

```bash
pip install git+https://github.com/Kh-Bobur/hangul-uz
```

No dependencies, Python 3.9+.

## Tests

```bash
python -m pytest
```

## Contributing

Pull requests are welcome, especially:

- more words, with Uzbek translations checked by a native speaker;
- sound-change rules across word boundaries (`못 만나요 → mon mannayo`);
- a Cyrillic Uzbek output mode;
- a JavaScript port for web apps and Telegram bots.

## License

- Code: MIT.
- Word list (`data/`): CC BY 4.0.

---

### O'zbekcha

`hangul-uz` koreyscha so'zlarning o'qilishini o'zbek lotin harflarida, qanday eshitilsa
shunday yozib beradi. Unda boshlovchilar uchun 166 ta koreyscha–o'zbekcha so'z ham bor.
Ochiq loyiha, hamma bepul foydalanishi mumkin.
