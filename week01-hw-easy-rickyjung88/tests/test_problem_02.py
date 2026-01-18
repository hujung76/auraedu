from problem_02 import is_parenthesis_string


def test_case_01():
    assert is_parenthesis_string(
        "()()(())((())())(())(())(())(()((((())(()(()))(())))))()(()((())((()())()(()))(((((())))))))"
    )


def test_case_02():
    assert is_parenthesis_string(
        "()(())()()()()()((()))()()(()(((()()()((()(()())))()))()))(()(()(())((()())())))"
    )


def test_case_03():
    assert is_parenthesis_string(
        "(())((((())(((())()(()))))())()())((()))(())()((()((((()))))()))(()())()((()))()()()((()))()()"
    )


def test_case_04():
    assert is_parenthesis_string(
        "()(()()())(())()(()()(((((()((())()))(((()(()))())()(()(())()()()()(((()))()))))()()())()((()()(((((()))))))))))"
    )


def test_case_05():
    assert is_parenthesis_string(
        "((()))()((())()(())((((())(((((()(()))))()((())))(((())())((()))()())))(())()(()(()()()()(()))(()((()())()(()())()))))))"
    )


def test_case_06():
    assert is_parenthesis_string(
        "()()((((((()))(()))(((((())))((())((()()(())))))(()()))((()((())((()(()))((((((((())()))))))))))))))"
    )


def test_case_07():
    assert is_parenthesis_string(
        "(((()())))((()()))(())()()((((()))(()()(()()()())(()()))()(((((((()(((())())()()(())))))))))))"
    )


def test_case_08():
    assert is_parenthesis_string(
        "(())()(((((())(()()()((()))())(((()((())())()(()))()()()(()(()()()((())))())())))()()))()())()()((())(())(()))()()"
    )


def test_case_09():
    assert is_parenthesis_string(
        "(())(()())(()()()()()((((((((())()()((()))((())(()()))()))))()(())())()(()()())(((()))()))))"
    )


def test_case_10():
    assert is_parenthesis_string(
        "(()()(()(())((()(())())()((((()())())()))))())()()((((()(((()(())(((()()))())(((())())((()(())))(())())((())))))))))"
    )


def test_case_11():
    assert is_parenthesis_string(
        "()((((()())())))()(())(((()))((())(((((()))())((()))())()()())))()()()(())(((())()))()"
    )


def test_case_12():
    assert is_parenthesis_string(
        "()(()((()((())()))))()(()()())((())())()()()()()((())()())()(()((())())(((()))))((()))(((((((()(()))))))))"
    )


def test_case_13():
    assert is_parenthesis_string(
        "()(()()()()()(()()())((()()((((()(())(((()))())()))()(((()(()()))()(())((()())))))))))"
    )


def test_case_14():
    assert is_parenthesis_string(
        "(())()()()(((())()((()(((()))()))((()(((())))(()(())(()))(()(())(()()()(((((((()()))))))))))))))"
    )


def test_case_15():
    assert is_parenthesis_string(
        "()(()((((()))(()()))()()(((())))))(())((((())))())()((()()((()(())()()()()((()))))))"
    )


def test_case_16():
    assert is_parenthesis_string(
        "(())(()(())()())()()((((((())))())())(()))()(())(((())))(())()()()((((()))))((()()(())))"
    )


def test_case_17():
    assert is_parenthesis_string(
        "(())()()((()))()()()()(()(()()(())()()))()((()((())()((((()))()())))()(()))(()))"
    )


def test_case_18():
    assert is_parenthesis_string(
        "()()(())()((()()(()()(((((((((()()))()())))(())))(()))(()()))((()())))((()))))()(())()()()((()((())))()())()()"
    )


def test_case_19():
    assert is_parenthesis_string(
        "()()()((()(()(()(((()()())()))))))()(((()))()(())(((()())())))()()((((())())()((())((((()))))())())())"
    )


def test_case_20():
    assert is_parenthesis_string(
        "((((()()()(()(()()(())()()))))((()()(()))))(()))()()(())()()()()()((((()((()))))))"
    )


def test_case_21():
    assert is_parenthesis_string(
        "()()((((((((((((()())(()()()((())(((()((()(()(())()))))())(())())((((())(())()((()())())(()())))))))))))))))))"
    )


def test_case_22():
    assert is_parenthesis_string(
        "()(()())(()((((()()()(()(((((()))()()())((((((()(()()())))(((()()(()(((((()()())()(((())(())))))))))))))))))))))))"
    )


def test_case_23():
    assert is_parenthesis_string(
        "()((()()())()())()(())()(())()((((((()()()))()())))())(()()())(())()()(()(()()(()))(())(())())"
    )


def test_case_24():
    assert is_parenthesis_string(
        "()(())()((()))()(()(())()(((())(((())((()))()())(())()))())(()))(())()()()((())())()()()(((((())))))()(()())()"
    )


def test_case_25():
    assert is_parenthesis_string(
        "(()()(((())((()(())()()()((())((()()()(()()))(()()())((()))()(())()((()()))))()))((())()()()(()((())))))))"
    )


def test_case_26():
    assert not is_parenthesis_string(
        "(()))(())(()((())()))()))()((())()))((()))()()(()("
    )


def test_case_27():
    assert not is_parenthesis_string("())())))((((()))(()())()()()((((()(((()(()")


def test_case_28():
    assert not is_parenthesis_string("(())))()())(()))()((()(()(()()(())))()(()")


def test_case_29():
    assert not is_parenthesis_string(
        "))())))((())()))((()))))()))))))((())))(())(())())"
    )


def test_case_30():
    assert not is_parenthesis_string("())))()((((((())()))((()))((((()))()(())((()((")


def test_case_31():
    assert not is_parenthesis_string("(()(()())()(((()()))())())(((())(())))()))))))((")


def test_case_32():
    assert not is_parenthesis_string(
        ")())((()))()((())))()((())))))))()())))()())((())())("
    )


def test_case_33():
    assert not is_parenthesis_string(
        ")((())()((((((())))()))()()()))()(((((()))())(()))))((()()("
    )


def test_case_34():
    assert not is_parenthesis_string(
        "(())()))())(()((()((()))()())()(((()(()(((())(())((()))("
    )


def test_case_35():
    assert not is_parenthesis_string(
        "(())()()((()()))()(()()))))()))(()(((())(((())()))))()"
    )


def test_case_36():
    assert not is_parenthesis_string(
        "((())))()()))())())()()))((())()))())))()()()())()(()((()(()"
    )


def test_case_37():
    assert not is_parenthesis_string(
        "()))()())))))(())())())())())())((((((((()(()))))))(())()"
    )


def test_case_38():
    assert not is_parenthesis_string(
        ")())))()(((()))))))((()())))(()()())(((()(()((((((("
    )


def test_case_39():
    assert not is_parenthesis_string(
        "(()())((((()((()()(((()((())(((()))))(()()))()((())("
    )


def test_case_40():
    assert not is_parenthesis_string("(())((((((((()(())()))()))()()())())))(((()((()(")


def test_case_41():
    assert not is_parenthesis_string("()()(())()(()()(()))(())((()((())))((()))")


def test_case_42():
    assert not is_parenthesis_string(
        "(((())))()))(())()))()))()))))())))(((()())(())((())(()(("
    )


def test_case_43():
    assert not is_parenthesis_string(
        "))())((()(())(())))(())()(()())((())()()()())))()"
    )


def test_case_44():
    assert not is_parenthesis_string(
        "))())())()()(()((())()((()(()(())((())))((()))(()))((((("
    )


def test_case_45():
    assert not is_parenthesis_string(
        ")((((((())((()()(((()()()())(()()())()())()((())((((("
    )


def test_case_46():
    assert not is_parenthesis_string("((()((()))))()(((()))()))((()(((())))())")


def test_case_47():
    assert not is_parenthesis_string("()))(()())((((()()))()))))((()((())((()((((())((")


def test_case_48():
    assert not is_parenthesis_string(
        "(())())((((((()()()))())()))(())()))))(((()(((())()())"
    )


def test_case_49():
    assert not is_parenthesis_string(
        ")()((()())((()))(()((()))))()))()(((()))()(()((()))()"
    )


def test_case_50():
    assert not is_parenthesis_string(
        "()((((((()(()))(((())()(()))))())()))()((()((((()"
    )
