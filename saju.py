from datetime import date

STEMS = ["갑", "을", "병", "정", "무", "기", "경", "신", "임", "계"]
BRANCHES = ["자", "축", "인", "묘", "진", "사", "오", "미", "신", "유", "술", "해"]

# Approximate solar-term (절기) start dates that begin each of the 12
# saju months. Real dates can shift by a day or two year to year; these are
# the commonly used average boundaries.
MONTH_BOUNDARIES = [
    (2, 4), (3, 6), (4, 5), (5, 6), (6, 6), (7, 7),
    (8, 8), (9, 8), (10, 8), (11, 8), (12, 7), (1, 6),
]

MONTH_STEM_START = {0: 2, 1: 4, 2: 6, 3: 8, 4: 0}
HOUR_STEM_START = {0: 0, 1: 2, 2: 4, 3: 6, 4: 8}

DAY_EPOCH = date(1900, 1, 31)  # known 갑자(jiazi) day


def _solar_month_number(month, day):
    """Return 1-12 saju month number for a given solar (month, day)."""
    for i in range(12):
        start_m, start_d = MONTH_BOUNDARIES[i]
        end_m, end_d = MONTH_BOUNDARIES[(i + 1) % 12]
        if start_m <= 12 and end_m == 1:
            # December -> January wraparound (month 11, 대설~소한)
            if (month, day) >= (start_m, start_d) or (month, day) < (end_m, end_d):
                return i + 1
        else:
            if (month, day) >= (start_m, start_d) and (month, day) < (end_m, end_d):
                return i + 1
    return 12


def year_pillar(d: date):
    adjusted_year = d.year if (d.month, d.day) >= (2, 4) else d.year - 1
    idx = (adjusted_year - 4) % 60
    return STEMS[idx % 10], BRANCHES[idx % 12]


def month_pillar(d: date, year_stem_idx: int):
    month_num = _solar_month_number(d.month, d.day)
    branch_idx = (month_num + 1) % 12
    group = year_stem_idx % 5
    stem_idx = (MONTH_STEM_START[group] + (month_num - 1)) % 10
    return STEMS[stem_idx], BRANCHES[branch_idx], month_num


def day_pillar(d: date):
    days = (d - DAY_EPOCH).days
    idx = days % 60
    return STEMS[idx % 10], BRANCHES[idx % 12], idx


def hour_pillar(hour: int, day_stem_idx: int):
    branch_idx = ((hour + 1) // 2) % 12
    group = day_stem_idx % 5
    stem_idx = (HOUR_STEM_START[group] + branch_idx) % 10
    return STEMS[stem_idx], BRANCHES[branch_idx]


ELEMENT_OF_STEM = {
    "갑": "목", "을": "목",
    "병": "화", "정": "화",
    "무": "토", "기": "토",
    "경": "금", "신": "금",
    "임": "수", "계": "수",
}


def calculate_saju(birth_date: date, birth_hour: int | None):
    y_stem, y_branch = year_pillar(birth_date)
    y_stem_idx = STEMS.index(y_stem)

    m_stem, m_branch, month_num = month_pillar(birth_date, y_stem_idx)

    d_stem, d_branch, day_idx = day_pillar(birth_date)
    d_stem_idx = STEMS.index(d_stem)

    h_stem = h_branch = None
    if birth_hour is not None:
        h_stem, h_branch = hour_pillar(birth_hour, d_stem_idx)

    pillars = {
        "year": {"stem": y_stem, "branch": y_branch},
        "month": {"stem": m_stem, "branch": m_branch},
        "day": {"stem": d_stem, "branch": d_branch},
    }
    if h_stem:
        pillars["hour"] = {"stem": h_stem, "branch": h_branch}

    element_counts = {"목": 0, "화": 0, "토": 0, "금": 0, "수": 0}
    for p in pillars.values():
        element_counts[ELEMENT_OF_STEM[p["stem"]]] += 1

    return {
        "pillars": pillars,
        "elements": element_counts,
    }


ZODIAC_RANGES = [
    ((1, 20), (2, 18), "물병자리"),
    ((2, 19), (3, 20), "물고기자리"),
    ((3, 21), (4, 19), "양자리"),
    ((4, 20), (5, 20), "황소자리"),
    ((5, 21), (6, 21), "쌍둥이자리"),
    ((6, 22), (7, 22), "게자리"),
    ((7, 23), (8, 22), "사자자리"),
    ((8, 23), (9, 22), "처녀자리"),
    ((9, 23), (10, 22), "천칭자리"),
    ((10, 23), (11, 21), "전갈자리"),
    ((11, 22), (12, 21), "사수자리"),
    ((12, 22), (1, 19), "염소자리"),
]

ZODIAC_BLURBS = {
    "물병자리": "독창적이고 자유로운 사고를 가진 별자리예요. 새로운 아이디어에 끌리는 편입니다.",
    "물고기자리": "감성적이고 직관이 뛰어난 별자리예요. 공감 능력이 강점입니다.",
    "양자리": "에너지가 넘치고 도전을 즐기는 별자리예요. 추진력이 강점입니다.",
    "황소자리": "꾸준하고 안정을 추구하는 별자리예요. 신뢰감이 강점입니다.",
    "쌍둥이자리": "호기심이 많고 소통에 능한 별자리예요. 적응력이 강점입니다.",
    "게자리": "따뜻하고 보호 본능이 강한 별자리예요. 배려심이 강점입니다.",
    "사자자리": "자신감이 넘치고 리더십이 있는 별자리예요. 카리스마가 강점입니다.",
    "처녀자리": "꼼꼼하고 분석적인 별자리예요. 디테일에 강합니다.",
    "천칭자리": "균형과 조화를 중시하는 별자리예요. 사교성이 강점입니다.",
    "전갈자리": "집중력이 강하고 통찰력이 뛰어난 별자리예요. 추진력이 강점입니다.",
    "사수자리": "모험을 즐기고 낙천적인 별자리예요. 개방성이 강점입니다.",
    "염소자리": "책임감이 강하고 목표지향적인 별자리예요. 인내심이 강점입니다.",
}


def calculate_zodiac(birth_date: date):
    md = (birth_date.month, birth_date.day)
    for start, end, name in ZODIAC_RANGES:
        if start <= end:
            if start <= md <= end:
                return name, ZODIAC_BLURBS[name]
        else:
            if md >= start or md <= end:
                return name, ZODIAC_BLURBS[name]
    return "알수없음", ""
