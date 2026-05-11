from queue import Queue
from collections import deque
import threading
import time

## Завдання 1. Імітація системи обробки заявок за допомогою `Queue` з модуля `queue`.
queue = Queue()
request_id = 1
is_running = True


def generate_request():
    global request_id

    request = f"Заявка №{request_id}"
    queue.put(request)
    print(f"Створено: {request}")

    request_id += 1


def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Оброблено: {request}")
    else:
        print("Черга пуста")


def wait_for_stop():
    global is_running
    input("Натисніть Enter для завершення програми...\n")
    is_running = False


def main():
    print("Система обробки заявок запущена.")

    stop_thread = threading.Thread(target=wait_for_stop)
    stop_thread.start()

    while is_running:
        generate_request()
        process_request()
        time.sleep(1)

    print("Програму завершено.")


if __name__ == "__main__":
    main()

## Завдання 2. Перевірка рядка на паліндром за допомогою deque з модуля collections.
def is_palindrome(text):
    normalized = "".join(text.lower().split())
    chars = deque(normalized)

    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False

    return True

def main():
    print("Перевірка на паліндром запущена.")
    print("Введіть рядок або 'q' для виходу.\n")

    while True:
        text = input("Введіть рядок: ")

        if text.lower() == 'q':
            print("Програму завершено.")
            break

        if is_palindrome(text):
            print("✔ Це паліндром\n")
        else:
            print("✘ Це НЕ паліндром\n")

if __name__ == "__main__":
    main()