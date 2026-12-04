"""Count how often each value appears using a dictionary."""


def frequencies(nums):
    counts = {}
    for value in nums:
        counts[value] = counts.get(value, 0) + 1
    return counts


if __name__ == "__main__":
    # Repeated values share a counter.
    assert frequencies([4, 2, 4]) == {4: 2, 2: 1}
    assert frequencies([]) == {}
    assert frequencies([-1, -1]) == {-1: 2}
    print(frequencies([4, 2, 4]))
