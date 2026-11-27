"""
Лабораторна робота № 11. Модуль 2 (Варіант 1).
Тестовий стенд верифікації поліморфізму, інкапсуляції та dunder-операторів
для модулів пам'яті RAMModule та ECCRAMModule.
Освітній компонент: Програмування на Python.
"""

import time
from hardware_entities import ECCRAMModule, RAMModule


def run_oop_testbench() -> None:
    """Виконує функціональне тестування об'єктно-орієнтованої моделі пам'яті."""
    header_sep = "=" * 90
    sub_sep = "-" * 90

    print(header_sep)
    print(f"{'ТЕСТОВИЙ СТЕНД ООП-МОДЕЛЮВАННЯ ПАМ`ЯТІ (ВАРІАНТ 1)':^90}")
    print(header_sep)

    # 1. Створення об'єктів базового та похідного класів
    ram1 = RAMModule(
        module_id="RAM-CH1",
        capacity_gb=16.0,
        frequency_mhz=3200.0,
        initial_samples=[12.4, 12.6, 12.5, 12.3, 12.7],
    )

    ram2 = RAMModule(
        module_id="RAM-CH2",
        capacity_gb=16.0,
        frequency_mhz=2400.0,
        initial_samples=[13.1, 13.0, 13.2, 12.9],
    )

    ecc_ram = ECCRAMModule(
        module_id="ECC-SRV-01",
        capacity_gb=64.0,
        frequency_mhz=4800.0,
        ecc_bits=8,
        initial_samples=[11.8, 11.9, 12.0, 11.7],
    )

    # 2. Демонстрація строкового відображення (__str__ та __repr__)
    print(f"{'1. СТРОКОВЕ ВІДОБРАЖЕННЯ ОБ`ЄКТІВ (__str__ та __repr__)':^90}")
    print(f" print(ram1):    {ram1}")
    print(f" print(ram2):    {ram2}")
    print(f" print(ecc_ram): {ecc_ram}")
    print(f" repr(ecc_ram):  {repr(ecc_ram)}")
    print(sub_sep)

    # 3. Перевірка роботи властивостей та валідації (@property)
    print(f"{'2. ІНКАПСУЛЯЦІЯ ТА ВАЛІДАЦІЯ ВЛАСТИВОСТЕЙ (@property)':^90}")
    print(f" Початкова частота ram2: {ram2.frequency_mhz} МГц")
    ram2.frequency_mhz = 3600.0
    print(f" Оновлена частота ram2:  {ram2.frequency_mhz} МГц")

    try:
        ram2.frequency_mhz = 400.0  # Спроба встановлення неприпустимої частоти
    except ValueError as err:
        print(f" [ЗАХИСТ СЕТЕРА ПРАЦЮЄ]: {err}")
    print(sub_sep)

    # 4. Протокол послідовностей (__len__ та __getitem__)
    print(f"{'3. ПРОТОКОЛ ПОСЛІДОВНОСТЕЙ (__len__, __getitem__)':^90}")
    print(f" Кількість відліків ram1 (len): {len(ram1)}")
    print(f" Доступ за індексом ram1[0]:    {ram1[0]:.2f}")
    print(f" Доступ за індексом ram1[4]:    {ram1[4]:.2f}")
    print(f" Зріз значень через ітератор:  {[ram1[i] for i in range(len(ram1))]}")
    print(sub_sep)

    # 5. Перевантаження оператора додавання (__add__ — Dual-Channel)
    print(f"{'4. ПЕРЕВАНТАЖЕННЯ АРИФМЕТИКИ (__add__ / Dual-Channel)':^90}")
    dual_channel = ram1 + ram2
    print(f" Результат ram1 + ram2:       {dual_channel}")
    print(f" Сумарний обсяг Dual-Channel: {dual_channel.capacity_gb:.1f} ГБ")
    print(f" Сумарний буфер:              {len(dual_channel)} відліків")
    print(sub_sep)

    # 6. Перевантаження операторів порівняння (__eq__, __lt__)
    print(f"{'5. ОПЕРАТОРИ ПОРІВНЯННЯ (__eq__, __lt__)':^90}")
    print(
        f" BW ram2: {ram2.bandwidth_gbps:.2f} ГБ/с | "
        f"BW ecc_ram: {ecc_ram.bandwidth_gbps:.2f} ГБ/с"
    )
    print(f" ram1 == ram2 ?    {ram1 == ram2} (Рівність ID, обсягу та частоти)")
    print(f" ram2 < ecc_ram ?  {ram2 < ecc_ram} (Порівняння за пропускною здатністю)")
    print(f" ecc_ram < ram2 ?  {ecc_ram < ram2}")
    print(sub_sep)

    # 7. Поліморфне сортування колекції різнорідних модулів пам'яті
    memory_cluster = [ram1, ram2, ecc_ram, dual_channel]
    print(f"{'6. ПОЛІМОРФНЕ СОРТУВАННЯ КЛАСТЕРА (sorted за пропускною здатністю)':^90}")
    sorted_cluster = sorted(memory_cluster)
    for idx, node in enumerate(sorted_cluster, start=1):
        print(f" Ранг {idx}: {node}")
    print(header_sep + "\n")


def main() -> None:
    """Головна точка входу лабораторної роботи."""
    t_start = time.perf_counter()
    run_oop_testbench()
    t_elapsed = time.perf_counter() - t_start
    print(f"Час виконання об'єктно-орієнтованого тестування: {t_elapsed * 1000:.3f} мс\n")


if __name__ == "__main__":
    main()