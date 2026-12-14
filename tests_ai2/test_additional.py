"""
calc.py — нэмэлт тестүүд: метаморф хамаарал ба монотон шинж чанар.
Зөвхөн спецификацийн хүчинтэй мужид ажиллана (мужийн зааг/алдааны замыг
test_calc.py аль хэдийн шалгасан тул энд давхардуулаагүй).
"""
import itertools

import pytest

from calc import letter_grade, gpa, scholarship, total_score


GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

# Хүчинтэй мужийн торон цэгүүд
SCORE_GRID = [0, 25, 59.99, 60, 65.5, 69.99, 70, 79.99, 80, 89.99, 90, 100]
GPA_GRID = [0.0, 1.5, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
CREDIT_GRID = [0, 11, 12, 14, 15, 30]

# total_score-ийн бүрэлдэхүүн тус бүрийн (нэр, байрлал, дээд хязгаар)
COMPONENTS = [("att", 0, 10), ("lab", 1, 40), ("quiz1", 2, 10),
              ("quiz2", 3, 10), ("exam", 4, 30)]
BASE_INPUTS = [
    (0, 0, 0, 0, 0),
    (5, 20, 5, 5, 15),
    (2, 35, 8, 1, 10),
    (9, 10, 0, 10, 29),
]


# =====================================================================
# letter_grade — монотон шинж
# =====================================================================

@pytest.mark.parametrize("low, high", [
    (a, b) for a, b in itertools.combinations(SCORE_GRID, 2)
])
def test_letter_grade_monotonic(low, high):
    # Оноо өсөхөд үсгэн дүн хэзээ ч буурахгүй
    assert GRADE_ORDER[letter_grade(low)] <= GRADE_ORDER[letter_grade(high)]


@pytest.mark.parametrize("lo, hi, grade", [
    (90, 100, "A"), (80, 89.99, "B"), (70, 79.99, "C"),
    (60, 69.99, "D"), (0, 59.99, "F"),
])
def test_letter_grade_constant_within_band(lo, hi, grade):
    # Метаморф: нэг завсар дотор оноог шилжүүлэхэд дүн өөрчлөгдөхгүй
    steps = 7
    for i in range(steps + 1):
        s = lo + (hi - lo) * i / steps
        assert letter_grade(s) == grade


# =====================================================================
# gpa — метаморф хамаарал
# =====================================================================

GPA_SAMPLES = [
    [95, 85, 75],
    [100, 0],
    [60, 70, 80, 90],
    [59.99, 89.99, 69.99, 100, 30],
]


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_permutation_invariant(scores):
    # Метаморф: дарааллыг сольход голч өөрчлөгдөхгүй
    expected = gpa(scores)
    for perm in itertools.permutations(scores):
        assert gpa(list(perm)) == pytest.approx(expected)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
@pytest.mark.parametrize("k", [2, 3, 5])
def test_gpa_replication_invariant(scores, k):
    # Метаморф: жагсаалтыг k удаа давтахад голч өөрчлөгдөхгүй
    assert gpa(scores * k) == pytest.approx(gpa(scores))


@pytest.mark.parametrize("scores, rep", [
    ([95, 85, 75], 85),        # голч 3 -> B оноо нэмнэ
    ([100, 0], 75),            # голч 2 -> C оноо нэмнэ
    ([60, 80], 75),            # голч 2
    ([100, 100], 92),          # голч 4
])
def test_gpa_adding_mean_point_keeps_mean(scores, rep):
    # Метаморф: голчтой тэнцүү оноо авсан дүн нэмэхэд голч хэвээр
    g = gpa(scores)
    assert gpa(scores + [rep]) == pytest.approx(g)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_adding_A_does_not_decrease(scores):
    assert gpa(scores + [100]) >= gpa(scores)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_adding_F_does_not_increase(scores):
    assert gpa(scores + [0]) <= gpa(scores)


@pytest.mark.parametrize("a, b", [
    ([95, 85], [70, 60, 0]),
    ([100], [80, 80, 80]),
    ([65, 75], [85, 95, 50, 100]),
])
def test_gpa_concat_is_weighted_mean(a, b):
    # Метаморф: нийлүүлсэн жагсаалтын голч = жигнэсэн дундаж
    expected = (gpa(a) * len(a) + gpa(b) * len(b)) / (len(a) + len(b))
    assert gpa(a + b) == pytest.approx(expected)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_within_bounds_and_matches_letters(scores):
    # gpa нь letter_grade-ийн үр дүнтэй нийцтэй, 0-4 мужид
    points = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
    expected = sum(points[letter_grade(s)] for s in scores) / len(scores)
    g = gpa(scores)
    assert 0 <= g <= 4
    assert g == pytest.approx(expected)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_monotonic_when_one_score_raised(scores):
    # Монотон: аль нэг оноог өсгөхөд голч буурахгүй
    base = gpa(scores)
    for i, s in enumerate(scores):
        for new in (s, min(100, s + 5), min(100, s + 15), 100):
            raised = list(scores)
            raised[i] = new
            assert gpa(raised) >= base


# =====================================================================
# scholarship — монотон ба метаморф
# =====================================================================

@pytest.mark.parametrize("credits", CREDIT_GRID)
@pytest.mark.parametrize("g1, g2", list(itertools.combinations(GPA_GRID, 2)))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    # gpa өсөхөд тэтгэлэг буурахгүй
    assert scholarship(g1, credits, False) <= scholarship(g2, credits, False)


@pytest.mark.parametrize("g", GPA_GRID)
@pytest.mark.parametrize("c1, c2", list(itertools.combinations(CREDIT_GRID, 2)))
def test_scholarship_monotonic_in_credits(g, c1, c2):
    # кредит өсөхөд тэтгэлэг буурахгүй
    assert scholarship(g, c1, False) <= scholarship(g, c2, False)


@pytest.mark.parametrize("g", GPA_GRID)
@pytest.mark.parametrize("c", CREDIT_GRID)
def test_scholarship_violation_never_increases(g, c):
    # Метаморф: зөрчил нэмэхэд тэтгэлэг өсөхгүй
    assert scholarship(g, c, True) <= scholarship(g, c, False)


@pytest.mark.parametrize("g", GPA_GRID)
@pytest.mark.parametrize("c", CREDIT_GRID)
def test_scholarship_result_in_allowed_set(g, c):
    assert scholarship(g, c, False) in {0, 50, 70, 100}


@pytest.mark.parametrize("g", GPA_GRID)
@pytest.mark.parametrize("c, c_more", [(15, 16), (15, 100), (12, 14), (0, 11)])
def test_scholarship_credits_within_band_irrelevant(g, c, c_more):
    # Метаморф: нэг кредитийн бүсэд (0-11, 12-14, 15+) шилжихэд үр дүн өөрчлөгдөхгүй
    assert scholarship(g, c, False) == scholarship(g, c_more, False)


@pytest.mark.parametrize("c", CREDIT_GRID)
@pytest.mark.parametrize("g, g_same", [
    (3.8, 3.95), (3.4, 3.6), (3.0, 3.2), (0.0, 2.9),
])
def test_scholarship_gpa_within_band_irrelevant(g, g_same, c):
    # Метаморф: нэг gpa бүсэд шилжүүлэхэд үр дүн өөрчлөгдөхгүй
    assert scholarship(g, c, False) == scholarship(g_same, c, False)


@pytest.mark.parametrize("scores, credits", [
    ([100, 95, 90], 15),
    ([85, 95], 12),
    ([80, 80], 0),
    ([60, 0], 20),
])
def test_scholarship_composes_with_gpa(scores, credits):
    # Метаморф: gpa-ийн дарааллыг сольсон ч тэтгэлэг ижил
    g1 = gpa(scores)
    g2 = gpa(list(reversed(scores)))
    assert scholarship(g1, credits, False) == scholarship(g2, credits, False)


# =====================================================================
# total_score — метаморф ба монотон (хүчинтэй мужид)
# =====================================================================

@pytest.mark.parametrize("inputs", BASE_INPUTS)
def test_total_score_quiz_swap_invariant(inputs):
    # Метаморф: quiz1, quiz2-ийг сольход нийт оноо өөрчлөгдөхгүй
    att, lab, q1, q2, exam = inputs
    assert total_score(att, lab, q1, q2, exam) == total_score(att, lab, q2, q1, exam)


@pytest.mark.parametrize("inputs, idx, delta", [
    (inp, idx, d)
    for inp in BASE_INPUTS
    for _, idx, upper in COMPONENTS
    for d in (0.5, 1, 3)
    if inp[idx] + d <= upper
])
def test_total_score_additive_per_component(inputs, idx, delta):
    # Метаморф: нэг бүрэлдэхүүнийг delta-аар өсгөхөд нийт оноо яг delta-аар өснө
    changed = list(inputs)
    changed[idx] += delta
    assert total_score(*changed) == pytest.approx(total_score(*inputs) + delta)


@pytest.mark.parametrize("name, idx, upper", COMPONENTS)
def test_total_score_monotonic_per_component(name, idx, upper):
    # Монотон: нэг бүрэлдэхүүн 0-оос дээд хязгаар хүртэл өсөхөд нийт буурахгүй
    base = [5, 20, 5, 5, 15]
    prev = None
    for i in range(11):
        args = list(base)
        args[idx] = upper * i / 10
        cur = total_score(*args)
        if prev is not None:
            assert cur >= prev
        prev = cur


@pytest.mark.parametrize("a, b", [
    ((1, 10, 2, 3, 5), (4, 15, 3, 2, 10)),
    ((5, 20, 5, 5, 15), (5, 20, 5, 5, 15)),
    ((0, 0, 0, 0, 0), (10, 40, 10, 10, 30)),
])
def test_total_score_additive_split(a, b):
    # Метаморф: хоёр хүчинтэй оролтын нийлбэр мөн хүчинтэй бол
    # total(a+b) = total(a) + total(b)
    s = tuple(x + y for x, y in zip(a, b))
    assert total_score(*s) == pytest.approx(total_score(*a) + total_score(*b))


@pytest.mark.parametrize("inputs", BASE_INPUTS + [(10, 40, 10, 10, 30)])
def test_total_score_complement_to_100(inputs):
    # Метаморф: (max - x) оролтын нийт = 100 - total(x)
    maxes = (10, 40, 10, 10, 30)
    complement = tuple(m - x for m, x in zip(maxes, inputs))
    assert total_score(*complement) == pytest.approx(100 - total_score(*inputs))


@pytest.mark.parametrize("k", [0, 0.25, 0.5, 0.75, 1])
def test_total_score_scaling_from_max(k):
    # Метаморф: бүх бүрэлдэхүүнийг дээд хязгаарын k хувиар авбал нийт = 100*k
    maxes = (10, 40, 10, 10, 30)
    assert total_score(*(m * k for m in maxes)) == pytest.approx(100 * k)


@pytest.mark.parametrize("inputs", BASE_INPUTS + [(10, 40, 10, 10, 30)])
def test_total_score_feeds_letter_grade_consistently(inputs):
    # Холбоо: хүчинтэй total_score нь letter_grade-ийн мужид багтана
    # ба нэг бүрэлдэхүүнийг өсгөхөд үсгэн дүн буурахгүй
    t = total_score(*inputs)
    g = letter_grade(t)
    raised = list(inputs)
    raised[4] = 30  # шалгалтыг дээд хязгаарт
    assert GRADE_ORDER[letter_grade(total_score(*raised))] >= GRADE_ORDER[g]