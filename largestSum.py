def largestSum(N, A):
    max_sum = 0
    for num in A:
        digit_sum = sum(int(d) for d in str(abs(num)))
        max_sum = max(max_sum, digit_sum)
    return max_sum


N = int(input())
A = list(map(int, input().split()))
print(largestSum(N, A))
