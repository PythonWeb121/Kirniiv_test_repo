import asyncio
import time
#
#
# async def water_flower(name, duration):
#     print(f"[Полив] Начинаю поливать {name}...")
#     await asyncio.sleep(duration)
#     print(f"[Полив] {name} успешно полит!")
#     return f"{name} готов"
#
# async def main():
#     start_time = time.time()
#
#     results = await asyncio.gather(
#         water_flower("Фикус", 2),
#         water_flower("Кактус", 1),
#         water_flower("Орхидея", 3)
#     )
#
#     end_time = time.time()
#     total_time = end_time - start_time
#
#     print("\n--- Итоги ---")
#     print("Результаты asyncio.gather:", results)
#     print(f"Общее время выполнения программы: {total_time:.2f} секунд")
#
# if __name__ == "__main__":
#     asyncio.run(main())


# Задача 3
import asyncio

async def cook_dish(name, duration, fail=False):
    await asyncio.sleep(duration)  #time.sleep()
    if fail:
        raise RuntimeError('Блюдо сгорело')
    return f'{name} готов'

async def main():
    print('Задача 3')
    # return_exceptions=True позволит не прерывать выполнение при ошибке
    results = await asyncio.gather(
       cook_dish('Салат', 1, fail=False),
       cook_dish('Запеканка', 2, fail = True),
       cook_dish('Компот',  3, fail = False),
       return_exceptions=True
    )
    for r in results:
        if isinstance(r, Exception):
            print(f'Ошибка: {r}')
        else:
            print(f'Успех: {r}')
asyncio.run(main())
# print(isinstance(5, int))

# Задача 4
async def alarm_clock():
    try:
        await asyncio.sleep(10)
        await task # ожидаем завершения корутины после отмены
        print('[Будильник] Пора вставать!')
    except asyncio.CancelledError:
        print('[Будильник] отменен пользователем')
        raise # проброс исключения для корректного завершения

async def main_alarm():
    print('Задача 4')
    task = asyncio.create_task(alarm_clock())
    print('[Я] проснулся раньше')
    task.cancel()

asyncio.run(main_alarm())
