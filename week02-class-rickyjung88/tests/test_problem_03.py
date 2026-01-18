from problem_03 import prime_factorization


def test_problem_03_case_001():
    assert prime_factorization(694805694243476) == {2: 2, 8607883: 1, 20179343: 1}


def test_problem_03_case_002():
    assert prime_factorization(601922257612900) == {
        2: 2,
        5: 2,
        7: 1,
        1549: 1,
        555125203: 1,
    }


def test_problem_03_case_003():
    assert prime_factorization(196992882502752) == {
        2: 5,
        3: 1,
        7: 1,
        31: 1,
        73: 1,
        677: 1,
        191341: 1,
    }


def test_problem_03_case_004():
    assert prime_factorization(129218423816979) == {3: 3, 7: 1, 131: 1, 5219048581: 1}


def test_problem_03_case_005():
    assert prime_factorization(166671636075296) == {
        2: 5,
        11: 1,
        19: 1,
        103: 1,
        241951439: 1,
    }


def test_problem_03_case_006():
    assert prime_factorization(627185521779143) == {991: 1, 19819: 1, 31933067: 1}


def test_problem_03_case_007():
    assert prime_factorization(824592963856817) == {347: 1, 359: 1, 2371: 1, 2791799: 1}


def test_problem_03_case_008():
    assert prime_factorization(523303167305408) == {2: 6, 7: 1, 1168087427021: 1}


def test_problem_03_case_009():
    assert prime_factorization(366779814773956) == {2: 2, 91694953693489: 1}


def test_problem_03_case_010():
    assert prime_factorization(208013700806919) == {3: 3, 7: 1, 376399: 1, 2924029: 1}


def test_problem_03_case_011():
    assert prime_factorization(826308913407990) == {
        2: 1,
        3: 1,
        5: 1,
        40993: 1,
        671910581: 1,
    }


def test_problem_03_case_012():
    assert prime_factorization(428379865302515) == {5: 1, 7: 1, 2341421: 1, 5227349: 1}


def test_problem_03_case_013():
    assert prime_factorization(707791454355305) == {
        5: 1,
        17: 1,
        97: 1,
        113: 1,
        1723: 1,
        440911: 1,
    }


def test_problem_03_case_014():
    assert prime_factorization(326413729287561) == {3: 1, 108804576429187: 1}


def test_problem_03_case_015():
    assert prime_factorization(716323964940387) == {3: 2, 37: 1, 2151123017839: 1}


def test_problem_03_case_016():
    assert prime_factorization(747990392623228) == {2: 2, 5743: 1, 32560960849: 1}


def test_problem_03_case_017():
    assert prime_factorization(963845601824040) == {
        2: 3,
        3: 1,
        5: 1,
        13: 2,
        1699: 1,
        5281: 1,
        5297: 1,
    }


def test_problem_03_case_018():
    assert prime_factorization(664864013409217) == {
        17: 1,
        29: 1,
        31: 1,
        53: 1,
        563: 1,
        1457941: 1,
    }


def test_problem_03_case_019():
    assert prime_factorization(609707707137712) == {2: 4, 887: 1, 42961366061: 1}


def test_problem_03_case_020():
    assert prime_factorization(396197163540533) == {19: 1, 139: 2, 3919: 1, 275393: 1}


def test_problem_03_case_021():
    assert prime_factorization(998333632267058) == {2: 1, 16218127: 1, 30778327: 1}


def test_problem_03_case_022():
    assert prime_factorization(85941282372919) == {85941282372919: 1}


def test_problem_03_case_023():
    assert prime_factorization(260162163526023) == {3: 3, 11: 1, 3307: 1, 264882637: 1}


def test_problem_03_case_024():
    assert prime_factorization(236341898294583) == {3: 1, 45533: 1, 1730187617: 1}


def test_problem_03_case_025():
    assert prime_factorization(76929650557637) == {29: 1, 37: 1, 2029: 1, 35335561: 1}


def test_problem_03_case_026():
    assert prime_factorization(267761427484966) == {2: 1, 17: 1, 54907: 1, 143430457: 1}


def test_problem_03_case_027():
    assert prime_factorization(27799749743686) == {2: 1, 10613: 1, 1309702711: 1}


def test_problem_03_case_028():
    assert prime_factorization(94723109297116) == {
        2: 2,
        89: 1,
        127: 1,
        7523: 1,
        278491: 1,
    }


def test_problem_03_case_029():
    assert prime_factorization(907189823287440) == {
        2: 4,
        3: 3,
        5: 1,
        7: 1,
        11: 1,
        5227: 1,
        1043521: 1,
    }


def test_problem_03_case_030():
    assert prime_factorization(978596140989293) == {67: 1, 181: 1, 6277: 1, 12855767: 1}


def test_problem_03_case_031():
    assert prime_factorization(244222325496112) == {2: 4, 661: 1, 23092126087: 1}


def test_problem_03_case_032():
    assert prime_factorization(228177920206666) == {
        2: 1,
        367: 1,
        2339: 1,
        10499: 1,
        12659: 1,
    }


def test_problem_03_case_033():
    assert prime_factorization(753861163403853) == {
        3: 2,
        71: 1,
        241: 1,
        9619: 1,
        508913: 1,
    }


def test_problem_03_case_034():
    assert prime_factorization(527275217078079) == {3: 1, 17: 1, 43: 1, 240435575503: 1}


def test_problem_03_case_035():
    assert prime_factorization(769583230605114) == {2: 1, 3: 1, 19219: 1, 6673805701: 1}


def test_problem_03_case_036():
    assert prime_factorization(765057540694388) == {
        2: 2,
        101: 1,
        109: 1,
        17383: 1,
        999451: 1,
    }


def test_problem_03_case_037():
    assert prime_factorization(749490914611413) == {
        3: 2,
        13: 1,
        383: 1,
        727: 1,
        23006329: 1,
    }


def test_problem_03_case_038():
    assert prime_factorization(573646663340168) == {2: 3, 11: 2, 34589: 1, 17132909: 1}


def test_problem_03_case_039():
    assert prime_factorization(376317721515612) == {
        2: 2,
        3: 1,
        197: 1,
        347: 1,
        458751739: 1,
    }


def test_problem_03_case_040():
    assert prime_factorization(726043572744208) == {2: 4, 1747: 1, 25974655579: 1}


def test_problem_03_case_041():
    assert prime_factorization(99258956534424) == {
        2: 3,
        3: 1,
        457: 1,
        5441: 1,
        1663273: 1,
    }


def test_problem_03_case_042():
    assert prime_factorization(67779471045145) == {5: 1, 13555894209029: 1}


def test_problem_03_case_043():
    assert prime_factorization(663941411842718) == {2: 1, 7559: 1, 43917278201: 1}


def test_problem_03_case_044():
    assert prime_factorization(419213672901501) == {3: 1, 713353: 1, 195888839: 1}


def test_problem_03_case_045():
    assert prime_factorization(118584527251990) == {
        2: 1,
        5: 1,
        1993: 1,
        2693: 1,
        2209451: 1,
    }


def test_problem_03_case_046():
    assert prime_factorization(954811925336514) == {
        2: 1,
        3: 1,
        7: 1,
        43: 1,
        809: 1,
        653508991: 1,
    }


def test_problem_03_case_047():
    assert prime_factorization(254428519002210) == {
        2: 1,
        3: 2,
        5: 1,
        7: 1,
        180361: 1,
        2239147: 1,
    }


def test_problem_03_case_048():
    assert prime_factorization(798853691618432) == {2: 7, 89: 1, 491: 1, 142818931: 1}


def test_problem_03_case_049():
    assert prime_factorization(706875453242413) == {7: 1, 13: 1, 7767862123543: 1}


def test_problem_03_case_050():
    assert prime_factorization(733407058217980) == {
        2: 2,
        5: 1,
        31: 1,
        3191: 1,
        370703419: 1,
    }
