import redis
from collections import Counter
import time
import os

r = redis.Redis(host='redis', port=6379)

counter = Counter()

TOP_N = int(os.getenv("TOP_N", 10))


def run():
    while True:
        word = r.rpop("words")

        if word:
            word = word.decode("utf-8")
            counter[word] += 1

        print("\033c", end="")
        print("📊 Top palabras:\n")

        for word, count in counter.most_common(TOP_N):
            print(f"{word}: {count}")

        time.sleep(1)


if __name__ == "__main__":
    run()