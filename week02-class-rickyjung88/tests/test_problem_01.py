from problem_01 import octet_satisfied


def test_problem_01_case_001():
    assert octet_satisfied(
        {
            1: {"element": "H", "connected": [2]},
            2: {"element": "C", "connected": [1, 3, 4, 5]},
            3: {"element": "H", "connected": [2]},
            4: {"element": "H", "connected": [2]},
            5: {"element": "C", "connected": [2, 6, 7]},
            6: {"element": "O", "connected": [5]},
            7: {"element": "O", "connected": [5, 8]},
            8: {"element": "H", "connected": [7]},
        }
    ) == {(2, 4): 1, (1, 2): 1, (5, 7): 1, (2, 3): 1, (5, 6): 2, (2, 5): 1, (7, 8): 1}


def test_problem_01_case_002():
    assert octet_satisfied(
        {1: {"element": "H", "connected": [2]}, 2: {"element": "H", "connected": [1]}}
    ) == {(1, 2): 1}


def test_problem_01_case_003():
    assert octet_satisfied(
        {
            1: {"element": "C", "connected": [2, 3, 4, 5]},
            2: {"element": "H", "connected": [1]},
            3: {"element": "H", "connected": [1]},
            4: {"element": "H", "connected": [1]},
            5: {"element": "H", "connected": [1]},
        }
    ) == {(1, 2): 1, (1, 3): 1, (1, 4): 1, (1, 5): 1}


def test_problem_01_case_004():
    assert octet_satisfied(
        {
            1: {"element": "N", "connected": [2, 3, 4]},
            2: {"element": "H", "connected": [1]},
            3: {"element": "H", "connected": [1]},
            4: {"element": "H", "connected": [1]},
        }
    ) == {(1, 2): 1, (1, 3): 1, (1, 4): 1}


def test_problem_01_case_005():
    assert (
        octet_satisfied(
            {
                1: {"element": "O", "connected": [2]},
                2: {"element": "O", "connected": [1, 3]},
                3: {"element": "O", "connected": [2]},
            }
        )
        is None
    )


def test_problem_01_case_006():
    assert octet_satisfied(
        {
            1: {"element": "C", "connected": [2, 3]},
            2: {"element": "O", "connected": [1]},
            3: {"element": "O", "connected": [1]},
        }
    ) == {(1, 2): 2, (1, 3): 2}


def test_problem_01_case_007():
    assert (
        octet_satisfied(
            {
                1: {"element": "N", "connected": [2, 3]},
                2: {"element": "O", "connected": [1]},
                3: {"element": "O", "connected": [1]},
            }
        )
        is None
    )


def test_problem_01_case_008():
    assert (
        octet_satisfied(
            {
                1: {"element": "C", "connected": [2]},
                2: {"element": "O", "connected": [1]},
            }
        )
        is None
    )


def test_problem_01_case_009():
    assert octet_satisfied(
        {
            1: {"element": "C", "connected": [2, 6, 7]},
            2: {"element": "C", "connected": [1, 3, 8]},
            3: {"element": "C", "connected": [2, 4, 9]},
            4: {"element": "C", "connected": [3, 6, 10]},
            5: {"element": "C", "connected": [4, 6, 11]},
            6: {"element": "C", "connected": [5, 1, 12]},
            7: {"element": "H", "connected": [1]},
            8: {"element": "H", "connected": [2]},
            9: {"element": "H", "connected": [3]},
            10: {"element": "H", "connected": [4]},
            11: {"element": "H", "connected": [5]},
            12: {"element": "H", "connected": [6]},
        }
    ) == {
        (6, 12): 1,
        (4, 10): 1,
        (1, 2): 2,
        (5, 11): 1,
        (3, 4): 2,
        (4, 6): 1,
        (2, 3): 1,
        (1, 7): 1,
        (3, 9): 1,
        (5, 6): 2,
        (1, 6): 1,
        (2, 8): 1,
    }


def test_problem_01_case_010():
    assert octet_satisfied(
        {
            1: {"element": "N", "connected": [2, 9, 21]},
            2: {"element": "C", "connected": [1, 3, 22]},
            3: {"element": "C", "connected": [2, 4, 12]},
            4: {"element": "C", "connected": [3, 5, 9]},
            5: {"element": "C", "connected": [4, 6, 23]},
            6: {"element": "C", "connected": [5, 7, 10]},
            7: {"element": "C", "connected": [6, 8, 24]},
            8: {"element": "C", "connected": [7, 9, 25]},
            9: {"element": "C", "connected": [8, 4, 1]},
            10: {"element": "O", "connected": [6, 11]},
            11: {"element": "H", "connected": [10]},
            12: {"element": "C", "connected": [3, 15, 13, 14]},
            13: {"element": "H", "connected": [12]},
            14: {"element": "H", "connected": [12]},
            15: {"element": "C", "connected": [12, 18, 16, 17]},
            16: {"element": "H", "connected": [15]},
            17: {"element": "H", "connected": [15]},
            18: {"element": "N", "connected": [15, 19, 20]},
            19: {"element": "H", "connected": [18]},
            20: {"element": "H", "connected": [18]},
            21: {"element": "H", "connected": [1]},
            22: {"element": "H", "connected": [2]},
            23: {"element": "H", "connected": [5]},
            24: {"element": "H", "connected": [7]},
            25: {"element": "H", "connected": [8]},
        }
    ) == {
        (3, 4): 1,
        (18, 20): 1,
        (4, 9): 2,
        (12, 13): 1,
        (8, 9): 1,
        (1, 9): 1,
        (1, 21): 1,
        (15, 17): 1,
        (18, 19): 1,
        (4, 5): 1,
        (5, 6): 2,
        (12, 15): 1,
        (3, 12): 1,
        (1, 2): 1,
        (10, 11): 1,
        (6, 7): 1,
        (15, 16): 1,
        (2, 22): 1,
        (6, 10): 1,
        (7, 24): 1,
        (12, 14): 1,
        (5, 23): 1,
        (2, 3): 2,
        (8, 25): 1,
        (15, 18): 1,
        (7, 8): 2,
    }
