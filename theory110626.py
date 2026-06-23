# Состояние гонки (race condition)

import asyncio
from concurrent.futures.process import ProcessPoolExecutor

shared_balance = 100
balance_lock = asyncio.Lock()

async def withdraw(amount, account_holder):
    global shared_balance
    # запрашиваем блокировку. если она занята-корутина подождет здесь
    async with balance_lock:
        print(f'[{account_holder}] проверяет баланс: {shared_balance}')
        if shared_balance >= amount:
            await asyncio.sleep(0.1)
            shared_balance -= amount
            print(f'[{account_holder}], {amount}.Баланс: {shared_balance}')
        else:
            print(f'{account_holder}. Недостаточно средств')

async def main():
    await asyncio.gather(
        withdraw(80, 'Vasia'),
        withdraw(60, 'Petia')
    )
asyncio.run(main())

'''asyncio.Lock - делает операцию атомарной. Механизм синхронизации 
блокировка'''

'''Главное правило ассихронности: если между проверкой общего состояния и его изменением есть хотя бы 
один await-этот кусок
когда обязан быть защищен блокировкой'''


# Плохой пример: так делать нельзя !!!
# is_locked = False
#
# async def bad_withdraw():
#     global is_locked
#     if not is_locked
#         is_locked = True
#         await asyncio.sleep(0.1)
#         is_locked = False

'''if not is_locked и ее изменения должны происходить атомарно, без единого await
'''


'''
# Потоки - позволяет выполнять код параллельно. 
Threads - обработка, выполнение которой назначается ОС.
Работают внутри одного процесса и делят между собой общую память
'''

# переключением управляет ОС
import threading
import time

def worker(name, delay):
    print(f'поток {name} начинает работу')
    time.sleep(delay)
    print(f'поток {name} завершил работу')

def main():
    print(f'[] главный поток. запуск дочерних потоков')
    thread_1 = threading.Thread(target=worker, args=('Petia', 2))
    thread_2 = threading.Thread(target=worker, args=('Vasia', 1))
    thread_1.start()
    thread_2.start()
    print(f'[главный поток]. ждем завершения Peti и Vasy')
    thread_1.join()
    thread_2.join()
    print('[главный поток]. программа закончена')

# main()


# shared_balance = 100
#
# def withdraw (account_holder, amount):
#     global shared_balance
#     print(account_holder, shared_balance)
#     if shared_balance >= amount:
#         time.sleep(0.1)
#         shared_balance -= amount
#         print(account_holder, amount, shared_balance)
#     else:
#         print(account_holder, 'недостаточно средств')
# def main2():
#     t1 = threading.Thread(target=withdraw, args=('petia', 80))
#     t2 = threading.Thread(target=withdraw, args=('vasia',60))
#     t1.start()
#     t2.start()
#     t1.join()
#     t2.join()

# PIPE
from multiprocessing import  Process, Pipe
# PIPE возвращает кортеж, принимает и отправляет данные с обоих концов
import time

def worker_pipe(conn):
    print('[worker] процесс запущен')
    time.sleep(1)
    conn.send('привет из дочернего процесса') #отправка
    parent_msg = conn.recv() #получение
    print('[worker]', parent_msg)
    conn.close() #закрываем канал связи

if __name__ == '__main__':
# создаем две стороны одного канала
# conn = Pipe(); parent_conn = conn[0]; child_conn = conn[1]
    parent_conn, child_conn = Pipe() #(1, 2)
    p = Process(target=worker_pipe, args=(child_conn,))
    p.start()
    print('[main] ожидание данных')
    received_msg = parent_conn.recv()
    print('[main] получено', received_msg)
    parent_conn.send('и тебе привет')
    p.join()
    print('[main] дочерний процесс завершен')

# пул процессов
'''
1) пул создает процессы = кол ядер (или нужное кол-во)
2) передаем ему задачу и список данных
3) сам распределяет элементы по свободным процессам
4) соберет результаты
5) вернет нам в правильном порядке
'''

import os

def sguare_worker(x):
    print(f'число {x} обрабатывается в процессе [PID] {os.getpid()}')
    return x * x

if __name__ == '__main__':
    numbers = [x for x in range(1000)]
    # max_workers максимальное количество процессов
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = executor.map(sguare_worker, numbers)

    print('\nФинальный результат')
    print(list(results))

# CPU-bound (зависимые от процессора)
# I/0-bound (зависимые от ввода/вывода)
# GIL - global interpreter lock

# DAEMON PROCESS
from multiprocessing import Process
import time
import sys

def heavy_worker():
    print('[worker] начинаем бесконечный цикл')
    try:
        while True:
            print('[worker] я работаю')
            time.sleep(0.5)
    except BaseException as e:
        print(f'[worker] Получен сигнал прерывания', e)

if __name__ == '__main__':
    p = Process(target=heavy_worker())
    p.start()
    time.sleep(3)
    print('[main] процесс работает слишком долго')
    p.terminate() #посылает сигнал SIGTERM
    p.join()
    print(f'[main] процесс остановки, код вывода {}')