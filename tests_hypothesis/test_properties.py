import pytest
from hypothesis import given, example, strategies as st
import calc


# 1. Output set
@given(score=st.integers(0, 100))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Monotonic
@given(a=st.integers(0, 100), b=st.integers(0, 100))
def test_letter_grade_monotonic(a, b):
    low, high = sorted([a, b])
    grades = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

    assert grades[calc.letter_grade(low)] <= grades[calc.letter_grade(high)]


# 3. Range
@given(scores=st.lists(
    st.integers(0, 100), min_size=1, max_size=30
))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 4. Metamorphic
@given(scores=st.lists(
    st.integers(0, 100), min_size=1, max_size=30
))
def test_gpa_duplicate_scores(scores):
    assert calc.gpa(scores) == pytest.approx(
        calc.gpa(scores + scores)
    )


# 5. Output set
@given(
    gpa_val=st.floats(0, 4, allow_nan=False),
    credits=st.integers(0, 40),
    has_violation=st.booleans()
)
def test_scholarship_valid_set(gpa_val, credits, has_violation):
    result = calc.scholarship(gpa_val, credits, has_violation)
    assert result in {0, 50, 70, 100}


# 6. Monotonic
@given(
    gpa_val=st.floats(0, 4, allow_nan=False),
    a=st.integers(0, 40),
    b=st.integers(0, 40)
)
def test_scholarship_monotonic(gpa_val, a, b):
    low, high = sorted([a, b])

    assert calc.scholarship(gpa_val, low, False) <= \
        calc.scholarship(gpa_val, high, False)


# 7. Invariant - Range
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


# 8. Invariant - Sum
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_sum(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam


# 9. Error contract
@pytest.mark.parametrize(
    "field, limit, side",
    [
        ("att", 10, "below"),
        ("lab", 40, "below"),
        ("quiz1", 10, "below"),
        ("quiz2", 10, "below"),
        ("exam", 30, "below"),
        ("att", 10, "above"),
        pytest.param(
            "lab", 40, "above",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Lab score 41 is incorrectly accepted"
            )
        ),
        ("quiz1", 10, "above"),
        ("quiz2", 10, "above"),
        ("exam", 30, "above"),
    ]
)
@example(
    att=0,
    lab=0,
    quiz1=0,
    quiz2=0,
    exam=0,
    offset=1
)
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30),
    offset=st.integers(1, 1000)
)
def test_total_score_invalid_field(
    field, limit, side, att, lab, quiz1, quiz2, exam, offset
):
    values = {
        "att": att,
        "lab": lab,
        "quiz1": quiz1,
        "quiz2": quiz2,
        "exam": exam,
    }

    if side == "below":
        values[field] = -offset
    else:
        values[field] = limit + offset

    with pytest.raises(ValueError):
        calc.total_score(**values)
