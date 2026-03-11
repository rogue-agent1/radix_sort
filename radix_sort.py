#!/usr/bin/env python3
"""radix_sort — LSD and MSD radix sort for integers and strings. Zero deps."""

def lsd_radix_sort(arr, base=10):
    if not arr: return arr
    neg = [x for x in arr if x < 0]
    pos = [x for x in arr if x >= 0]
    def _sort(a):
        if not a: return a
        mx = max(a)
        exp = 1
        while mx // exp > 0:
            buckets = [[] for _ in range(base)]
            for x in a:
                buckets[(x // exp) % base].append(x)
            a = [x for b in buckets for x in b]
            exp *= base
        return a
    neg_sorted = list(reversed(_sort([-x for x in neg])))
    return [-x for x in neg_sorted] + _sort(pos)

def msd_string_sort(arr):
    if len(arr) <= 1: return arr
    def _sort(a, depth):
        if len(a) <= 1: return a
        buckets = {}
        done = []
        for s in a:
            if depth >= len(s):
                done.append(s)
            else:
                buckets.setdefault(s[depth], []).append(s)
        result = done
        for ch in sorted(buckets):
            result.extend(_sort(buckets[ch], depth + 1))
        return result
    return _sort(arr, 0)

def main():
    nums = [170, 45, 75, 90, 802, 24, 2, 66, -5, -100, 0]
    print(f"Input:  {nums}")
    print(f"Sorted: {lsd_radix_sort(nums)}")
    words = ["banana", "apple", "cherry", "app", "bat", "band", "application"]
    print(f"\nStrings: {words}")
    print(f"MSD sorted: {msd_string_sort(words)}")

if __name__ == "__main__":
    main()
