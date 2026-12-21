from time import sleep, time
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self.start = time()

    def __exit__(self, exc_type, exc_value, traceback):
        print(f'time: {time() - self.start:.4f}')


@contextmanager
def cm_timer_2():
    start = time()
    yield
    print(f'time: {time() - start:.4f}')


if __name__ == '__main__':
    with cm_timer_1():
        sleep(5.5)

    with cm_timer_2():
        sleep(5.5)
