def str_multiply(s1, s2):
    len1 = len(s1)
    len2 = len(s2)
    result = [0] * (len1 + len2)

    for i in range(1, len1 + 1):
        a = int(s1[len1 - i])
        for j in range(1, len2 + 1):
            b = int(s2[len2 - j])

            pos = len1 + len2 - i - j+1

            # 加上当前计算量
            result[pos] += a * b

            # 处理进位
            result[pos - 1] += result[pos] // 10
            result[pos] %= 10

    return result

print(str_multiply('3', '6'))   # [1, 8]