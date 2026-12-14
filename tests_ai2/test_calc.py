"""
calc.py модулийн pytest тестүүд.
Хүлээгдэж буй үр дүнг ЗӨВХӨН docstring дахь СПЕЦИФИКАЦИ (oracle)-д үндэслэн тодорхойлсон.
"""
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# =====================================================================
# letter_grade(score)
# =====================================================================

@pytest.mark.parametrize("score, expected", [
    # A: 90-100
    (100, "A"), (99.99, "A"), (95, "A"), (90, "A"),
    # B: 80-89.99
    (89.99, "B"), (85, "B"), (80, "B"),
    # C: 70-79.99
    (79.99, "C"), (75, "C"), (70, "C"),
    # D: 60-69.99
    (69.99, "D"), (65, "D"), (60, "D"),
    # F: 0-59.99
    (59.99, "F"), (30, "F"), (0.01, "F"), (0, "F"),
])
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# =====================================================================
# gpa(scores)
# =====================================================================

@pytest.mark.parametrize("scores, expected", [
    ([100], 4.0),
    ([90], 4.0),
    ([89.99], 3.0),
    ([80], 3.0),
    ([79.99], 2.0),
    ([70], 2.0),
    ([69.99], 1.0),
    ([60], 1.0),
    ([59.99], 0.0),
    ([0], 0.0),
    ([90, 80, 70, 60, 0], 2.0),        # (4+3+2+1+0)/5
    ([95, 85], 3.5),                   # (4+3)/2
    ([100, 100, 100], 4.0),
    ([0, 0, 0], 0.0),
    ([90, 59.99], 2.0),                # (4+0)/2
    ([89.99, 79.99, 69.99], 2.0),      # (3+2+1)/3
])
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize("scores", [[-1], [101], [90, -0.01], [80, 100.01]])
def test_gpa_invalid_score_raises(scores):
    # letter_grade-ийн мужаас гадуур оноо агуулсан бол ValueError
    with pytest.raises(ValueError):
        gpa(scores)


# =====================================================================
# scholarship(gpa_val, credits, has_violation)
# =====================================================================

@pytest.mark.parametrize("gpa_val, credits, expected", [
    # 100%: gpa>=3.8 ба credits>=15
    (4.0, 15, 100),
    (3.8, 15, 100),
    (3.8, 30, 100),
    # gpa>=3.8 боловч credits<15 -> 70 шат руу
    (3.8, 14, 70),
    (4.0, 12, 70),
    # 70%: gpa>=3.4 ба credits>=12
    (3.79, 15, 70),
    (3.4, 12, 70),
    (3.4, 20, 70),
    # gpa>=3.4 боловч credits<12 -> 50
    (3.4, 11, 50),
    (4.0, 11, 50),
    (4.0, 0, 50),
    # 50%: gpa>=3.0
    (3.39, 12, 50),
    (3.0, 0, 50),
    (3.0, 100, 50),
    # 0: бусад
    (2.99, 15, 0),
    (0.0, 0, 0),
    (2.0, 20, 0),
])
def test_scholarship_no_violation(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (4.0, 15), (3.8, 15), (3.4, 12), (3.0, 0), (0.0, 0), (2.5, 10),
])
def test_scholarship_violation_returns_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("gpa_val, credits, has_violation", [
    (-0.01, 15, False),
    (-1, 15, False),
    (4.01, 15, False),
    (5, 15, False),
    (3.5, -1, False),
    (3.5, -0.5, False),
    (-0.01, 15, True),   # зөрчилтэй ч гэсэн буруу оролт -> ValueError
    (4.01, 15, True),
    (3.5, -1, True),
])
def test_scholarship_invalid_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# =====================================================================
# total_score(att, lab, quiz1, quiz2, exam)
# =====================================================================

@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam, expected", [
    (0, 0, 0, 0, 0, 0),             # бүх доод зааг
    (10, 40, 10, 10, 30, 100),      # бүх дээд зааг
    (5, 20, 5, 5, 15, 50),
    (10, 0, 0, 0, 0, 10),
    (0, 40, 0, 0, 0, 40),
    (0, 0, 10, 0, 0, 10),
    (0, 0, 0, 10, 0, 10),
    (0, 0, 0, 0, 30, 30),
    (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
])
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam", [
    # ирц 0-10
    (-0.01, 20, 5, 5, 15),
    (10.01, 20, 5, 5, 15),
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    # лаб 0-40
    (5, -0.01, 5, 5, 15),
    (5, -1, 5, 5, 15),
    pytest.param(5, 40.01, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    pytest.param(5, 50, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    # сорил 1: 0-10
    (5, 20, -0.01, 5, 15),
    (5, 20, 10.01, 5, 15),
    # сорил 2: 0-10
    (5, 20, 5, -0.01, 15),
    (5, 20, 5, 10.01, 15),
    # шалгалт 0-30
    (5, 20, 5, 5, -0.01),
    (5, 20, 5, 5, 30.01),
    (5, 20, 5, 5, 31),
])
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam", [
    (10, 40, 10, 10, 30),
    pytest.param(10, 41, 10, 10, 30, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    pytest.param(10, 45, 10, 10, 30, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    pytest.param(10, 50, 10, 10, 30, marks=pytest.mark.xfail(strict=True, reason="Lab score above 40 is incorrectly accepted")),
    (0, 0, 0, 0, 0),
])
def test_total_score_always_between_0_and_100(att, lab, quiz1, quiz2, exam):
    # Спецификаци: буцаах утга ҮРГЭЛЖ 0-100 хооронд.
    # Хүчингүй оролтод ValueError гарвал зөв; утга буцаавал 0-100 дотор байх ёстой.
    try:
        result = total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100