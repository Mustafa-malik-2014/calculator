from math import *


# this is where I learn random shit and DO random shit

# this is a tokenizer which turns long equations into teeny tiny chunks.

def tokenizer(equation=None, caller=None):
    if equation is None:
        equation = input("enter equation: ")
    if caller is None:
        caller = input("enter caller: ")
    equation = equation.replace(" ", "")
    if caller != "ver3":
        equation = equation.replace("(", "")
        equation = equation.replace(")", "")
    bucket = ""
    tokens = []
    index = 0
    for i in equation:
        if i == "(" and index > 0 and equation[index-1].isdigit() and caller == "ver3":
            if bucket != "":
                tokens.append(bucket)
                bucket = ""
                tokens.append("*")
        if i in ["-", "+"] and index > 0 and equation[index-1] in ["e", "E"]:
            bucket += i
            index += 1
        elif i == "-" and index > 0 and equation[index-1] in ["+", "*", "/", "^", "-", "("] and bucket == "":
            bucket += i
            index += 1
        elif i == "-" and index == 0 and bucket == "":
            bucket += i
            index += 1
        elif i in ["+", "*", "/", "^", "-"]:
            if bucket == "":
                tokens.append(i)
                index += 1
            elif bucket != "":
                tokens.append(bucket)
                tokens.append(i)
                bucket = ""
                index += 1
        elif i in ["(", ")"]:
            if bucket != "":
                tokens.append(bucket)
                tokens.append(i)
                bucket = ""
                index += 1
                if i == ")" and index < len(equation) and equation[index] == "(" and caller == "ver3":
                    tokens.append("*")
            elif bucket == "":
                tokens.append(i)
                index += 1
                if i == ")" and index < len(equation) and equation[index] == "(" and caller == "ver3":
                    tokens.append("*")
        else:
            bucket += i
            index += 1
    if bucket == "":
        return tokens
    else:
        tokens.append(bucket)
        return tokens


# this is ver1 strict left to right 1 operator calculator stupid buffoon genius idiot calculator

def calculator_ver1(equation=None):
    if equation is None:
        equation = input("enter equation: ")
    tokens = tokenizer(equation=equation, caller="ver1")
    operators = {"+": lambda a, b: a + b,
                 "-": lambda a, b: a - b,
                 "*": lambda a, b: a * b,
                 "/": lambda a, b: a / b,
                 "^": lambda a, b: a ** b, }
    num1 = 0
    operator = ""
    num2 = 0
    loop_count = 0
    for i in tokens:
        loop_count += 1
        if i not in operators and i.replace(".", "", 1).strip("-").isdigit() and loop_count == 1:
            num1 = float(i)
        elif i.replace(".", "", 1).strip("-").isdigit() and i not in operators and loop_count == 3:
            num2 = float(i)
        else:
            operator += i
    answer = operators[operator](num1, num2)
    return answer

# this is a helper function to check if a number is in valid scientific notation so some random joe shmo doesn't blow my claculator up :|


def not_valid_scientific_notation(s):
    if s[0] == "-":
        if s[1].isdigit():
            s_start = s[1]
    else:
        s_start = s[0]
    count = {"+": 0,
             "-": 0}
    if s_start.isdigit() and s[-1].isdigit() and s[-1].isdigit():
        if 0 < s.count("e") < 2 or 0 < s.count("E") < 2:
            if "e" in s:
                for i in s[s.index("e")::]:
                    if i in ["+", "-"]:
                        count[i] += 1
                for i in count:
                    if count[i] > 1:
                        return True
            elif "E" in s:
                for i in s[s.index("E")::]:
                    if i in ["+", "-"]:
                        count[i] += 1
                for i in count:
                    if count[i] > 1:
                        return True
            return False
    else:
        return True
# this is a flexible multiple operator calculator i call him ... ver2 :|


def calculator_ver2(equation=None, caller=None, tokens=None):
    if tokens is None:
        if equation is None:
            equation = input("enter equation: ")
        if caller is None:
            tokens = tokenizer(equation=equation, caller="ver2")
        else:
            tokens = tokenizer(equation=equation, caller=caller)
    operators = {"+": lambda a, b: a + b,
                 "-": lambda a, b: a - b,
                 "*": lambda a, b: a * b,
                 "/": lambda a, b: a / b,
                 "^": lambda a, b: a ** b}
    ops = ["+", "-", "*", "(", "/", "^", ")"]
    for i in tokens:
        if i in operators or i in ["(", ")"]:
            continue
        if i.count(".") > 1:
            raise SyntaxError("too many decimals you buffoon")
        elif i in [".", "+.", "-."]:
            raise SyntaxError("stop messing with decimals you buffoon")
        if "e" in i.lower() and not_valid_scientific_notation(i):
            raise SyntaxError(
                "stop messing with scientific notation you buffoon")
    while "^" in tokens:
        for i, j in enumerate(tokens[::-1]):
            if j == "^":
                if 0 < len(tokens)-i-1 < len(tokens)-1:
                    if tokens[(len(tokens)-i-1)-1] not in ops and tokens[(len(tokens)-i-1)+1] not in ops:
                        num1 = float(tokens[(len(tokens)-i-1) - 1])
                        num2 = float(tokens[(len(tokens)-i-1) + 1])
                        result = operators[j](num1, num2)
                        tokens[(len(tokens)-i-1) -
                               1: (len(tokens)-i-1) + 2] = [str(result)]
                        break
                    else:
                        raise SyntaxError("i'm out of words why you buffoon")

                else:
                    raise SyntaxError(
                        "what is that standalone ^ doing there ? ... idiotic buffoon")
    while "*" in tokens or "/" in tokens:
        for i, j in enumerate(tokens):
            if j == "*" or j == "/":
                if 0 < i < len(tokens)-1:
                    if tokens[i - 1] not in ops and tokens[i + 1] not in ops:
                        num1 = float(tokens[i - 1])
                        num2 = float(tokens[i + 1])
                        if j == "/" and num2 == 0:
                            raise ZeroDivisionError(
                                "stop dividing by zero you genius buffoon")
                        result = operators[j](num1, num2)
                        tokens[i - 1: i + 2] = [str(result)]
                        break
                    else:
                        raise SyntaxError(
                            "i had to put gaurdrails just to protect my baby from buffoons like you")
                else:
                    raise SyntaxError(
                        f"what is that {j} doing there you buffoon")

    while "+" in tokens or "-" in tokens:
        for i, j in enumerate(tokens):
            if j == "+" or j == "-":
                if 0 < i < len(tokens)-1:
                    if tokens[i - 1] not in ops and tokens[i + 1] not in ops:
                        num1 = float(tokens[i - 1])
                        num2 = float(tokens[i + 1])
                        result = operators[j](num1, num2)
                        tokens[i - 1: i + 2] = [str(result)]
                        break
                    else:
                        raise SyntaxError(
                            "hey i got you a gift \n ... it's ... this error message you buffoon hahahahahaha \n *continues maniacal laugh")
                else:
                    raise SyntaxError(
                        "domain expansion , clapback mischievous users")

    return float(tokens[0])


# ver3 hell yeaaaahhh baby.

def calculator_ver3(equation=None):
    if equation is None:
        equation = input("enter equation: ")
    tokens = tokenizer(equation=equation, caller="ver3")
    depth = 0
    for i in equation:
        if i == "(":
            depth += 1
        if i == ")":
            depth -= 1
            if depth < 0:
                raise SyntaxError(
                    "stop messing around with parantheses you buffoon")
    if depth != 0:
        raise SyntaxError("stop messing around with parantheses you buffoon")
    while ")" in tokens:
        idx2 = tokens.index(")")
        idx1 = None
        for i in range(idx2-1, -1, -1):
            if tokens[i] == "(":
                idx1 = i
                break
        if idx1 is None:
            raise SyntaxError("uneven number of paranthesis ... you buffoon")
        if idx2 == idx1 + 1:
            tokens[idx1:idx2+1] = []
            continue
        calc1 = calculator_ver2(tokens=tokens[idx1+1:idx2], caller="ver3")
        tokens = tokens[0:idx1] + [str(calc1)] + tokens[idx2+1:]
    if len(tokens) > 0 and tokens[0].strip() != "":
        return calculator_ver2(tokens=tokens, caller="ver3")
    else:
        raise SyntaxError(
            "stop messing with unusual paraentheses please i hate you buffoon")


if __name__ == "__main__":
    func = int(input())
    funcs = {1: calculator_ver1,
             2: calculator_ver2,
             3: calculator_ver3}
    if func in funcs:
        print(funcs[func]())
