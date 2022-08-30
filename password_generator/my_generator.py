import string
import random


def run(length, symbols, nums, lc_chr, uc_chr, a_chr):
    """A customizable function that generates and returns different types of password

    Args:
        length (int): Length of password
        symbols (bool): Include or exclude symbols ( e.g. @#$% )
        nums (bool): Include or exclude numbers
        lc_chr (bool): Include or exclude lowercase characters
        uc_chr (bool): Include or exclude uppercase characters
        a_chr (bool): Include or exclude ambiguous characters ( e.g. 0, O, 1, l, I, | )

    Returns:
        str: Generated Password
    """
    SYMBOLS = symbols and list("""~`! @#$%^&*()_-+={[}]|\:;"'<,>.?/""")
    NUMS = nums and list(range(10))
    LC_CHR = lc_chr and list(string.ascii_lowercase)
    UC_CHR = uc_chr and list(string.ascii_uppercase)

    if not a_chr:
        if SYMBOLS:
            SYMBOLS.remove("|")
        if NUMS:
            NUMS.remove(0)
            NUMS.remove(1)
        if LC_CHR:
            LC_CHR.remove("l")
        if UC_CHR:
            UC_CHR.remove("I")
            UC_CHR.remove("O")

    ALL_OPTIONS = [SYMBOLS, NUMS, LC_CHR, UC_CHR]

    OPTIONS = [OPTION for OPTION in ALL_OPTIONS if OPTION]

    if not OPTIONS:
        return ""

    password = ""

    for _ in range(length + 1):
        ran = random.randint(0, len(OPTIONS) - 1)
        ran2 = random.randint(0, len(OPTIONS[ran]) - 1)
        password += str(OPTIONS[ran][ran2])

    return password
