from typing import Optional

VALENCE_ELECTRONS = {
    "H": 1,
    "He": 2,
    "Li": 1,
    "Be": 2,
    "B": 3,
    "C": 4,
    "N": 5,
    "O": 6,
    "F": 7,
    "Ne": 8,
    "Na": 1,
    "Mg": 2,
    "Al": 3,
    "Si": 4,
    "P": 5,
    "S": 6,
    "Cl": 7,
    "Ar": 8,
    "K": 1,
    "Ca": 2,
}
"""
최외각 전자의 개수 딕셔너리
"""

MAXIMUM_VALENCE = {
    "H": 2,
    "He": 2,
    "Li": 8,
    "Be": 8,
    "B": 8,
    "C": 8,
    "N": 8,
    "O": 8,
    "F": 8,
    "Ne": 8,
    "Na": 8,
    "Mg": 8,
    "Al": 8,
    "Si": 8,
    "P": 8,
    "S": 8,
    "Cl": 8,
    "Ar": 8,
    "K": 8,
    "Ca": 8,
}
"""
최외각에 들어갈 수 있는 최대 전자의 개수 딕셔너리
"""

ACETIC_ACID = {
    1: {
        "element": "H",
        "connected": [2],
    },
    2: {
        "element": "C",
        "connected": [1, 3, 4, 5],
    },
    3: {
        "element": "H",
        "connected": [2],
    },
    4: {
        "element": "H",
        "connected": [2],
    },
    5: {
        "element": "C",
        "connected": [2, 6, 7],
    },
    6: {
        "element": "O",
        "connected": [5],
    },
    7: {
        "element": "O",
        "connected": [5, 8],
    },
    8: {
        "element": "H",
        "connected": [7],
    },
}
"""
아세트산의 딕셔너리 표현
"""


def octet_satisfied(structure: dict) -> Optional[list[tuple]]:
    """
    주어진 구조식을 바탕으로 가능한 옥텟 규칙 구조 하나를 리턴하는 함수.
    예) octet_satisfied(ACETIC_ACID) -> {(2, 4): 1, (1, 2): 1, (5, 7): 1, (2, 3): 1, (5, 6): 2, (2, 5): 1, (7, 8): 1}
    """
    raise NotImplementedError
