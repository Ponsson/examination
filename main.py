import argparse
import random
from typing import List, Optional
# Индекс в текущем списке может отличаться от исходного. Сохраняйте оба.
def handle_count(args):
    count = args.count
    values = read_array(args.values)
    return count, values

def partition(arr: List[int], left: int, right: int, rng: random.Random) -> int:
    q = rng.randint(left, right)
    arr[q], arr[right] = arr[right], arr[q]
    pivot = arr[right]
    i = left
    for j in range(left, right):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[right] = arr[right], arr[i]
    return i


def statistic(values: List[int], k: int, seed: Optional[int] = None) -> int:
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k должно быть целым числом")
    if len(values) == 0:
        raise ValueError("Список не может быть пустым")
    if k < 1 or k > len(values):
        raise ValueError(f"k ({k}) вне диапазона [1, {len(values)}]")
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        elif target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]


def read_array(values):
    text = " ".join(str(v) for v in values)
    values = text.split()
    for w in range(len(values)):
        values[w] = int(values[w])
    return values


    

def selection(values,count):
    n = len(values)
    for a in range(2)
        for i in range(0, n - 1):
            best = i
            for j in range(i + 1, n):
                if values[j] < values[best]:
                    best = j
            values[i], values[best] = values[best], values[i]
            
print(selection(python))

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()




def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--values', type=int, nargs='+', required=True)
    parser.add_argument('--count', type=int, required=True)
    parser.add_argument('--budget', type=int)
    args = parser.parse_args()
    return handle_count(args)
    
    
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
