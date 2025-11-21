import requests
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt

# Завантаження тексту з URL
def get_text(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

# Map функція - підрахунок слів
def map_words(text_chunk):
    words = text_chunk.split()
    return Counter(words)

# Reduce функція - об'єднання результатів
def reduce_counters(counters):
    total = Counter()
    for counter in counters:
        total.update(counter)
    return total

# Розбиття тексту на шматки для багатопотоковості
def chunk_text(text, n_chunks):
    words = text.split()
    chunk_size = len(words) // n_chunks + 1
    return [' '.join(words[i*chunk_size:(i+1)*chunk_size]) for i in range(n_chunks)]

# Візуалізація топ-слов
def visualize_top_words(counter, top_n=10):
    most_common = counter.most_common(top_n)
    words, counts = zip(*most_common)
    plt.bar(words, counts)
    plt.xticks(rotation=45)
    plt.show()

# Головний блок
if __name__ == "__main__":
    url = "https://www.gutenberg.org/files/1342/1342-0.txt"  # приклад URL
    text = get_text(url)

    chunks = chunk_text(text, 4)  # кількість потоків
    with ThreadPoolExecutor(max_workers=4) as executor:
        counters = list(executor.map(map_words, chunks))

    total_counter = reduce_counters(counters)
    visualize_top_words(total_counter, top_n=10)

