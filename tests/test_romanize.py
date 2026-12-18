import pytest
from hangul_uz import romanize

CASES = [
    ("감사합니다", "gamsahamnida"),
    ("괜찮아요", "gvenchanayo"),
    ("알겠습니다", "algessimnida"),
    ("수고하셨습니다", "sugohasyossimnida"),
    ("안녕하세요", "annyonghaseyo"),
    ("같이", "gachi"),
    ("없어요", "opsoyo"),
    ("맑고", "malkko"),
    ("축하해요", "chukaheyo"),
    ("좋다", "jota"),
    ("신라", "silla"),
    ("설날", "sollal"),
    ("먹는", "mongnun"),
    ("학교", "hakkyo"),
    ("싱거워요", "singovoyo"),
    ("화장실 어디예요?", "hvajangsil odiyeyo?"),
    ("저는 Linda예요.", "jonun Lindayeyo."),
]


@pytest.mark.parametrize("ko,expected", CASES)
def test_romanize(ko, expected):
    assert romanize(ko) == expected
