import json
import sys
from pathlib import Path

if __package__:
    from .unique import Unique
    from .gen_random import gen_random
    from .print_result import print_result
    from .cm_timer import cm_timer_1
else:
    from unique import Unique
    from gen_random import gen_random
    from print_result import print_result
    from cm_timer import cm_timer_1


@print_result
def f1(arg):
    return sorted(Unique(map(lambda x: x['job-name'], arg), ignore_case=True), key=str.lower)


@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith('программист'), arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + ' с опытом Python', arg))


@print_result
def f4(arg):
    return [f'{name}, зарплата {salary} руб.' for name, salary in zip(arg, gen_random(len(arg), 100000, 200000))]


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name('sample_jobs.json')
    with open(path, encoding='utf-8') as f:
        data = json.load(f)

    with cm_timer_1():
        f4(f3(f2(f1(data))))
