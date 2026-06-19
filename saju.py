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

STEM_MEANING = {
    "갑": "갑(甲)목 - 크고 곧게 뻗어가는 나무처럼 강한 추진력과 정직함을 지닙니다.",
    "을": "을(乙)목 - 풀이나 덩굴처럼 유연하고 적응력이 뛰어나며 부드러운 처세를 잘합니다.",
    "병": "병(丙)화 - 태양처럼 밝고 강렬한 에너지로 주변을 이끄는 리더십을 지닙니다.",
    "정": "정(丁)화 - 촛불, 등불처럼 은은하지만 꾸준한 따뜻함과 섬세함을 지닙니다.",
    "무": "무(戊)토 - 큰 산이나 대지처럼 묵직하고 신뢰감 있는 안정감을 지닙니다.",
    "기": "기(己)토 - 논밭처럼 포용력이 크고 실속을 중시하는 현실적인 성향입니다.",
    "경": "경(庚)금 - 잘 제련된 강철처럼 결단력 있고 원칙을 중시합니다.",
    "신": "신(辛)금 - 보석이나 칼날처럼 예리하고 섬세한 미적 감각을 지닙니다.",
    "임": "임(壬)수 - 큰 강이나 바다처럼 포용력이 크고 지혜로운 통찰력을 지닙니다.",
    "계": "계(癸)수 - 이슬, 빗물처럼 섬세하고 직관이 뛰어나며 적응력이 좋습니다.",
}

BRANCH_MEANING = {
    "자": "자(子) - 지혜와 시작의 기운, 밤의 고요함 속 새로운 흐름을 의미합니다.",
    "축": "축(丑) - 인내와 축적의 기운, 묵묵히 쌓아가는 끈기를 의미합니다.",
    "인": "인(寅) - 도약과 추진의 기운, 활동적이고 진취적인 에너지를 의미합니다.",
    "묘": "묘(卯) - 성장과 유연함의 기운, 부드럽게 뻗어나가는 생명력을 의미합니다.",
    "진": "진(辰) - 변화와 포용의 기운, 큰 그림을 보는 역량을 의미합니다.",
    "사": "사(巳) - 통찰과 집중의 기운, 치밀하게 파고드는 힘을 의미합니다.",
    "오": "오(午) - 열정과 확산의 기운, 밝고 적극적인 에너지를 의미합니다.",
    "미": "미(未) - 조화와 배려의 기운, 따뜻하게 품어주는 성향을 의미합니다.",
    "신": "신(申) - 민첩함과 변화 대응력의 기운, 기회를 빠르게 포착하는 힘을 의미합니다.",
    "유": "유(酉) - 정교함과 완성의 기운, 디테일을 세심하게 다루는 능력을 의미합니다.",
    "술": "술(戌) - 책임과 보호의 기운, 신의를 지키는 든든함을 의미합니다.",
    "해": "해(亥) - 포용과 마무리의 기운, 깊은 사고와 배려심을 의미합니다.",
}

ELEMENT_DESC = {
    "목": "목(木) - 성장, 추진력, 시작하는 힘을 상징합니다. 많으면 진취적이지만 과하면 조급해질 수 있어요.",
    "화": "화(火) - 열정, 표현력, 확산하는 힘을 상징합니다. 많으면 활기차지만 과하면 감정 기복이 커질 수 있어요.",
    "토": "토(土) - 안정, 신뢰, 중재하는 힘을 상징합니다. 많으면 묵직하지만 과하면 고집스러워질 수 있어요.",
    "금": "금(金) - 결단력, 원칙, 정리하는 힘을 상징합니다. 많으면 단호하지만 과하면 냉정해질 수 있어요.",
    "수": "수(水) - 지혜, 유연함, 흐르는 힘을 상징합니다. 많으면 통찰력이 좋지만 과하면 우유부단해질 수 있어요.",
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

    pillar_readings = {}
    for key, p in pillars.items():
        pillar_readings[key] = {
            "stem_text": STEM_MEANING[p["stem"]],
            "branch_text": BRANCH_MEANING[p["branch"]],
        }

    dominant_element = max(element_counts, key=element_counts.get)
    missing_elements = [el for el, c in element_counts.items() if c == 0]

    element_summary = ELEMENT_DESC[dominant_element]
    if missing_elements:
        missing_names = ", ".join(missing_elements)
        element_summary += (
            f" 사주에 {missing_names} 기운이 없어서, 부족한 기운을 보완하는 색이나 방향, "
            f"활동을 의식적으로 가까이하면 균형을 맞추는 데 도움이 될 수 있어요."
        )

    return {
        "pillars": pillars,
        "pillar_readings": pillar_readings,
        "elements": element_counts,
        "dominant_element": dominant_element,
        "element_summary": element_summary,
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
    "물병자리": (
        "독창적이고 자유로운 사고를 가진 별자리예요. 새로운 아이디어와 변화에 끌리는 편이고, "
        "정해진 틀에 얽매이기보다 스스로 길을 만들어가는 것을 좋아합니다. 인도주의적인 가치관을 "
        "가진 경우가 많아 사회적인 활동이나 공동체에도 관심이 많아요."
    ),
    "물고기자리": (
        "감성적이고 직관이 뛰어난 별자리예요. 다른 사람의 감정을 빠르게 알아채는 공감 능력이 강점이고, "
        "예술적인 감각이나 상상력도 풍부한 편입니다. 다만 감정에 깊이 몰입하는 만큼 스스로를 돌보는 "
        "시간도 중요해요."
    ),
    "양자리": (
        "에너지가 넘치고 도전을 즐기는 별자리예요. 망설임보다 행동이 먼저인 추진력이 강점이라 새로운 "
        "일을 시작할 때 두려움이 적습니다. 솔직하고 직선적인 성격이라 주변 사람들에게 신뢰를 주지만, "
        "조급함은 늘 경계할 부분이에요."
    ),
    "황소자리": (
        "꾸준하고 안정을 추구하는 별자리예요. 한번 정한 목표는 끝까지 밀고 나가는 신뢰감이 강점이고, "
        "현실적이고 실속 있는 선택을 잘합니다. 변화보다 익숙함을 선호하는 편이라 새로운 환경에는 "
        "적응 시간이 조금 필요할 수 있어요."
    ),
    "쌍둥이자리": (
        "호기심이 많고 소통에 능한 별자리예요. 다양한 분야에 관심을 가지고 빠르게 학습하는 적응력이 "
        "강점이고, 대화를 통해 사람들과 쉽게 친해집니다. 다만 한 가지에 오래 집중하는 것이 숙제가 "
        "될 수 있어요."
    ),
    "게자리": (
        "따뜻하고 보호 본능이 강한 별자리예요. 가족이나 가까운 사람을 잘 챙기는 배려심이 강점이고, "
        "정서적인 안정감을 중요하게 생각합니다. 한번 마음을 연 사람에게는 깊은 신뢰와 애정을 보여줘요."
    ),
    "사자자리": (
        "자신감이 넘치고 리더십이 있는 별자리예요. 무대 위에서 빛나는 카리스마가 강점이고, 사람들을 "
        "이끌고 동기부여하는 능력이 뛰어납니다. 인정받고 싶은 마음이 큰 만큼, 주변의 노고도 함께 "
        "인정해주는 태도가 도움이 돼요."
    ),
    "처녀자리": (
        "꼼꼼하고 분석적인 별자리예요. 디테일을 놓치지 않는 섬세함이 강점이고, 계획적이고 체계적으로 "
        "일을 처리합니다. 완벽을 추구하는 성향이 강한 만큼, 스스로에게 너그러워지는 연습도 필요해요."
    ),
    "천칭자리": (
        "균형과 조화를 중시하는 별자리예요. 양쪽의 입장을 잘 헤아리는 사교성과 중재력이 강점이고, "
        "미적 감각도 뛰어난 편입니다. 결정을 내릴 때 신중한 만큼 시간이 걸릴 수 있어요."
    ),
    "전갈자리": (
        "집중력이 강하고 통찰력이 뛰어난 별자리예요. 한번 마음먹은 일은 끝까지 파고드는 추진력이 "
        "강점이고, 사람의 본질을 꿰뚫어보는 직관도 뛰어납니다. 신뢰가 쌓이기 전까지는 마음을 잘 "
        "열지 않는 편이에요."
    ),
    "사수자리": (
        "모험을 즐기고 낙천적인 별자리예요. 새로운 경험과 배움에 열려있는 개방성이 강점이고, 자유롭게 "
        "사고하는 것을 좋아합니다. 큰 그림을 보는 데 강한 만큼, 세세한 마무리는 의식적으로 챙기는 것이 "
        "좋아요."
    ),
    "염소자리": (
        "책임감이 강하고 목표지향적인 별자리예요. 묵묵히 노력해서 결과를 만들어내는 인내심이 강점이고, "
        "현실적인 계획을 세우는 데 능숙합니다. 자신과 타인 모두에게 기준이 높은 편이라, 가끔은 여유를 "
        "두는 것도 필요해요."
    ),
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
