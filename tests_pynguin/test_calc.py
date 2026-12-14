#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.scholarship(gpa_val=False, credits=True, has_violation=None)
    assert var_0 == 0
    var_21 = calc_.letter_grade(score=var_0)
    assert var_21 == "F"


@pytest.mark.xfail(strict=True)
def test_1():
    calc_.gpa(scores={"Шалгалт 0-30 хооронд": -587.16, "Лаб 0-40 хооронд": False})


def test_2():
    var_13 = calc_.scholarship(gpa_val=3.4, credits=10, has_violation=-1018.93)
    assert var_13 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xeb6#\x9c\x13\x8f\x1a\x0b\xaa8}\xaa\xec\xde")


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"O\xb9R")


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1419.33,
            credits=-1199.07,
            has_violation={
                "Лаб 0-40 хооронд": 'obC@sUH"/\rA',
                "Ирц 0-10 хооронд": "/6PAZ @o6bfT^P`s*0Q",
            },
        )


def test_7():
    var_0 = calc_.gpa(scores=b"^T")
    assert var_0 == pytest.approx(3.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"a=\x84\xb2\x08\xe9\x8dj")


def test_9():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-1485.61])


@pytest.mark.xfail(strict=True)
def test_10():
    var_28 = calc_.gpa(scores=[True, True, 3.8])
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.total_score(
        att=var_28,
        lab=var_28,
        quiz1=var_28,
        quiz2=complex(1553.7, 1067.632),
        exam={0, False, 3.8},
    )


def test_11():
    var_0 = calc_.scholarship(gpa_val=True, credits=True, has_violation=False)
    assert var_0 == 0
    var_34 = calc_.total_score(att=var_0, lab=var_0, quiz1=0, quiz2=var_0, exam=var_0)
    assert var_34 == 0


def test_12():
    var_27 = calc_.gpa(scores=(True,))
    assert var_27 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1827, has_violation=var_27)


def test_13():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=False, has_violation=set())
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1325.34,
            lab=var_0,
            quiz1={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 2,
                "Сорил 0-10 хооронд": -764.17,
                "Ирц 0-10 хооронд": 2251,
            },
            quiz2=var_0,
            exam=var_0,
        )


def test_14():
    var_0 = calc_.scholarship(gpa_val=3, credits=1102, has_violation=False)
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=None, has_violation=1584.59)


def test_15():
    var_31 = lambda *args, **kwargs: "N`JU\r??"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-6103, lab={}, quiz1={"E#khSulkdym][y", -1551.64}, quiz2={}, exam=var_31
        )


def test_16():
    var_0 = calc_.scholarship(gpa_val=False, credits=True, has_violation=None)
    assert var_0 == 0


def test_17():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    var_45 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-2464.05, quiz1=var_0, quiz2=var_0, exam=var_45)


def test_18():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    var_44 = complex
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-1919, quiz2=var_44, exam=var_44)


def test_19():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=376.11,
            quiz2=var_0,
            exam=lambda *args, **kwargs: 2482,
        )


def test_20():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=2449, exam=-268.55)


def test_21():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=1481, quiz1=set(), quiz2=663.37, exam=True)


def test_22():
    var_0 = calc_.scholarship(gpa_val=3, credits=1102, has_violation=False)
    assert var_0 == 50


def test_23():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1273)


def test_24():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    var_34 = calc_.total_score(att=var_0, lab=var_0, quiz1=0, quiz2=var_0, exam=var_0)
    assert var_34 == 0
    var_51 = lambda *args, **kwargs: "8xlkfyl8)dj2<"
    with pytest.raises(ValueError):
        calc_.total_score(att=var_34, lab=var_0, quiz1=var_0, quiz2=-1563, exam=var_51)


def test_25():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=False, has_violation=set())
    assert var_0 == 50


def test_26():
    var_0 = calc_.scholarship(gpa_val=2, credits=2475.0, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-2363.3)
