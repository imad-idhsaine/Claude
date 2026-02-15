import sys


def sort_words_by_length(words, group_size=20):
    """Sort each group of words from shortest to longest."""
    result = []
    for i in range(0, len(words), group_size):
        group = words[i:i + group_size]
        group.sort(key=len)
        result.extend(group)
    return result


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            words = [line.strip() for line in f if line.strip()]
    else:
        words = [line.strip() for line in sys.stdin if line.strip()]

    sorted_words = sort_words_by_length(words)
    for word in sorted_words:
        print(word)


if __name__ == "__main__":
    main()
