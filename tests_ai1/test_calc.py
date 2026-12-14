import pytest
import calc


# Letter grade — Boundary value analysis
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ]
)
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# GPA
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([90, 80], 3.5),
    ]
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


# Scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 10, False, 50),
        (2.9, 15, False, 0),
        (4.0, 20, True, 0),
    ]
)
def test_scholarship(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


# Total score — Valid inputs
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
    ]
)
def test_total_score(
    att, lab, quiz1, quiz2, exam, expected
):
    assert calc.total_score(
        att, lab, quiz1, quiz2, exam
    ) == expected


# Total score — Invalid inputs
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, 31),
    ]
)
def test_total_score_invalid(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(
            att, lab, quiz1, quiz2, exam
        )


# Lab score boundary
@pytest.mark.xfail(strict=True, reason="Lab score above 40 is accepted")
def test_lab_score_above_maximum():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


# Coverage improvement - iteration 2

# Missing line 41
def test_gpa_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


# Missing line 47
@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.1, 15),
        (4.1, 15),
        (3.5, -1),
    ]
)
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)
