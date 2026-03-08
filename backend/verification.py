def verify_rule(rule):

    if "IF" in rule and "THEN" in rule:
        return True

    return False


def ethical_check(age):

    if age < 18:
        return "Minor detected – ensure ethical compliance"

    return "No ethical issues"