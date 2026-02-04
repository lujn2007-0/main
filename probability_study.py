#!/usr/bin/env python3
import math
import random

def ncr(n: int, r: int) -> int:
    if r < 0 or r > n:
        return 0
    return math.comb(n, r)

def prompt_int(message: str, min_value: int | None = None) -> int:
    while True:
        value = input(message).strip()
        if value.isdigit() or (value.startswith("-") and value[1:].isdigit()):
            number = int(value)
            if min_value is None or number >= min_value:
                return number
        print("输入无效，请输入符合要求的整数。")

def show_formula_sheet() -> None:
    print("\n=== 高中概率常用公式 ===")
    print("1) 古典概率：P(A) = |A| / |Ω|")
    print("2) 互斥事件：P(A∪B) = P(A) + P(B)")
    print("3) 一般加法公式：P(A∪B) = P(A)+P(B)-P(A∩B)")
    print("4) 条件概率：P(A|B) = P(A∩B) / P(B)")
    print("5) 独立事件：P(A∩B) = P(A)P(B)")
    print("6) 组合数：C(n,r) = n! / (r!(n-r)!)")


def quiz_basic_probability() -> None:
    total = prompt_int("样本空间元素个数 |Ω| = ", min_value=1)
    favorable = prompt_int("事件A的元素个数 |A| = ", min_value=0)
    if favorable > total:
        print("|A| 不能大于 |Ω|。\n")
        return
    probability = favorable / total
    print(f"P(A) = {favorable}/{total} = {probability:.4f}\n")


def quiz_union_probability() -> None:
    pa = prompt_int("P(A) 的分子 = ", min_value=0)
    pa_den = prompt_int("P(A) 的分母 = ", min_value=1)
    pb = prompt_int("P(B) 的分子 = ", min_value=0)
    pb_den = prompt_int("P(B) 的分母 = ", min_value=1)
    pab = prompt_int("P(A∩B) 的分子 = ", min_value=0)
    pab_den = prompt_int("P(A∩B) 的分母 = ", min_value=1)
    p_a = pa / pa_den
    p_b = pb / pb_den
    p_ab = pab / pab_den
    p_union = p_a + p_b - p_ab
    print(f"P(A∪B) = {p_union:.4f}\n")


def quiz_conditional_probability() -> None:
    p_ab_num = prompt_int("P(A∩B) 的分子 = ", min_value=0)
    p_ab_den = prompt_int("P(A∩B) 的分母 = ", min_value=1)
    p_b_num = prompt_int("P(B) 的分子 = ", min_value=0)
    p_b_den = prompt_int("P(B) 的分母 = ", min_value=1)
    p_ab = p_ab_num / p_ab_den
    p_b = p_b_num / p_b_den
    if p_b == 0:
        print("P(B) 不能为 0。\n")
        return
    p_a_given_b = p_ab / p_b
    print(f"P(A|B) = {p_a_given_b:.4f}\n")


def quiz_combinatorics() -> None:
    n = prompt_int("总人数 n = ", min_value=0)
    r = prompt_int("选取人数 r = ", min_value=0)
    if r > n:
        print("r 不能大于 n。\n")
        return
    print(f"C({n},{r}) = {ncr(n, r)}\n")


def random_practice() -> None:
    print("\n=== 随机练习题 ===")
    modes = [
        ("古典概率", "classical"),
        ("条件概率", "conditional"),
        ("组合数", "combination"),
    ]
    name, mode = random.choice(modes)
    print(f"题型：{name}")
    if mode == "classical":
        total = random.randint(6, 20)
        favorable = random.randint(1, total)
        answer = favorable / total
        print(f"样本空间有 {total} 个结果，事件A有 {favorable} 个结果。求 P(A)。")
        input("按回车查看答案... ")
        print(f"答案：{favorable}/{total} = {answer:.4f}\n")
    elif mode == "conditional":
        p_ab_num = random.randint(1, 8)
        p_ab_den = random.randint(p_ab_num + 1, 12)
        p_b_num = random.randint(p_ab_num, 10)
        p_b_den = random.randint(p_b_num + 1, 12)
        p_ab = p_ab_num / p_ab_den
        p_b = p_b_num / p_b_den
        print(f"已知 P(A∩B) = {p_ab_num}/{p_ab_den}, P(B) = {p_b_num}/{p_b_den}。求 P(A|B)。")
        input("按回车查看答案... ")
        print(f"答案：{(p_ab / p_b):.4f}\n")
    else:
        n = random.randint(5, 12)
        r = random.randint(2, min(5, n))
        print(f"从 {n} 人中选 {r} 人有多少种？")
        input("按回车查看答案... ")
        print(f"答案：C({n},{r}) = {ncr(n, r)}\n")


def main() -> None:
    actions = {
        "1": ("公式速查", show_formula_sheet),
        "2": ("古典概率计算", quiz_basic_probability),
        "3": ("并集概率计算", quiz_union_probability),
        "4": ("条件概率计算", quiz_conditional_probability),
        "5": ("组合数计算", quiz_combinatorics),
        "6": ("随机练习题", random_practice),
        "0": ("退出", None),
    }

    while True:
        print("\n=== 高中概率学习助手 ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        choice = input("请选择功能：").strip()
        if choice == "0":
            print("再见！")
            return
        action = actions.get(choice)
        if not action:
            print("无效选项，请重试。")
            continue
        action[1]()


if __name__ == "__main__":
    main()
