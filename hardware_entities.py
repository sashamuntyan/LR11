"""
Лабораторна робота № 11. Модуль 1 (Варіант 1).
Об'єктно-орієнтована модель модуля оперативної пам'яті (RAMModule)
та серверного модуля з корекцією помилок (ECCRAMModule).
Інкапсуляція (@property), наслідування та перевантаження dunder-методів.
Освітній компонент: Програмування на Python.
"""

from typing import List, Optional


class RAMModule:
    """Базовий клас модуля оперативної пам'яті."""

    def __init__(
        self,
        module_id: str,
        capacity_gb: float,
        frequency_mhz: float,
        initial_samples: Optional[List[float]] = None,
    ):
        self.__module_id: str = str(module_id).strip()
        self.__capacity_gb: float = 0.0
        self.__frequency_mhz: float = 0.0

        # Ініціалізація через сетери для запуску валідації інваріантів
        self.capacity_gb = capacity_gb
        self.frequency_mhz = frequency_mhz

        # Інкапсульований буфер вимірювань/відліків
        self.__samples_buffer: List[float] = (
            [float(s) for s in initial_samples] if initial_samples else []
        )

    @property
    def module_id(self) -> str:
        """Повертає ідентифікатор модуля пам'яті (тільки для читання)."""
        return self.__module_id

    @property
    def capacity_gb(self) -> float:
        """Геттер обсягу пам'яті в ГБ."""
        return self.__capacity_gb

    @capacity_gb.setter
    def capacity_gb(self, value: float) -> None:
        """Сетер обсягу пам'яті з валідацією додатного значення."""
        if not isinstance(value, (int, float)):
            raise TypeError("Обсяг пам'яті повинен бути числовим значенням.")
        if value <= 0.0:
            raise ValueError(f"Обсяг пам'яті ({value} ГБ) повинен бути додатним.")
        self.__capacity_gb = float(value)

    @property
    def frequency_mhz(self) -> float:
        """Геттер тактової частоти пам'яті в МГц."""
        return self.__frequency_mhz

    @frequency_mhz.setter
    def frequency_mhz(self, rate: float) -> None:
        """Сетер тактової частоти з валідацією мінімального порогу."""
        if not isinstance(rate, (int, float)):
            raise TypeError("Частота пам'яті повинна бути числовим значенням.")
        if rate < 800.0:
            raise ValueError(
                f"Частота пам'яті ({rate} МГц) нижча за мінімальний поріг 800.0 МГц."
            )
        self.__frequency_mhz = float(rate)

    @property
    def bandwidth_gbps(self) -> float:
        """
        Обчислювана властивість: теоретична пропускна здатність каналу (ГБ/с).
        Для 64-бітної шини даних (8 байтів за такт):
        BW [ГБ/с] = (Frequency [МГц] * 8 байт) / 1000
        """
        return (self.__frequency_mhz * 8.0) / 1000.0

    def append_sample(self, sample_val: float) -> None:
        """Додає новий виміряний відлік до внутрішнього буфера."""
        if not isinstance(sample_val, (int, float)):
            raise TypeError("Значення відліку повинно бути числом.")
        self.__samples_buffer.append(float(sample_val))

    # --- Перевантаження Dunder-методів протоколу послідовностей ---

    def __len__(self) -> int:
        """Повертає кількість елементів у буфері при виклику len(obj)."""
        return len(self.__samples_buffer)

    def __getitem__(self, index: int) -> float:
        """Забезпечує пряму індексацію елементів буфера: obj[i]."""
        return self.__samples_buffer[index]

    # --- Перевантаження Dunder-методів представлення ---

    def __repr__(self) -> str:
        """Офіційне рядкове представлення об'єкта для розробника."""
        return (
            f"RAMModule(module_id='{self.__module_id}', "
            f"capacity_gb={self.__capacity_gb}, "
            f"frequency_mhz={self.__frequency_mhz}, "
            f"samples_count={len(self.__samples_buffer)})"
        )

    def __str__(self) -> str:
        """Форматований рядок для інженерних звітів."""
        return (
            f"RAM [{self.__module_id}] | Обсяг: {self.__capacity_gb:.1f} ГБ | "
            f"Частота: {self.__frequency_mhz:.1f} МГц | "
            f"BW: {self.bandwidth_gbps:.2f} ГБ/с | Буфер: {len(self)} відліків"
        )

    # --- Перевантаження операторів порівняння ---

    def __eq__(self, other: object) -> bool:
        """Перевірка рівності: однакові ID, обсяг та частота."""
        if not isinstance(other, RAMModule):
            return False
        return (
            self.module_id == other.module_id
            and self.capacity_gb == other.capacity_gb
            and self.frequency_mhz == other.frequency_mhz
        )

    def __lt__(self, other: "RAMModule") -> bool:
        """Порівняння 'менше' (<) за пропускною здатністю."""
        if not isinstance(other, RAMModule):
            return NotImplemented
        return self.bandwidth_gbps < other.bandwidth_gbps

    # --- Перевантаження оператора додавання (+) ---

    def __add__(self, other: "RAMModule") -> "RAMModule":
        """
        Оператор додавання (+): об'єднання обсягів каналів Dual-Channel.
        Сумує обсяг пам'яті, зберігає максимальну частоту та об'єднує буфери.
        """
        if not isinstance(other, RAMModule):
            return NotImplemented

        combined_id = f"{self.module_id}+{other.module_id}"
        combined_capacity = self.capacity_gb + other.capacity_gb
        max_frequency = max(self.frequency_mhz, other.frequency_mhz)
        combined_samples = self.__samples_buffer + other.__samples_buffer

        return RAMModule(
            module_id=combined_id,
            capacity_gb=combined_capacity,
            frequency_mhz=max_frequency,
            initial_samples=combined_samples,
        )


class ECCRAMModule(RAMModule):
    """Похідний клас серверного модуля пам'яті з підтримкою ECC."""

    def __init__(
        self,
        module_id: str,
        capacity_gb: float,
        frequency_mhz: float,
        ecc_bits: int,
        initial_samples: Optional[List[float]] = None,
    ):
        super().__init__(module_id, capacity_gb, frequency_mhz, initial_samples)
        self.__ecc_bits: int = 0
        self.ecc_bits = ecc_bits

    @property
    def ecc_bits(self) -> int:
        """Геттер кількості бітів корекції помилок ECC."""
        return self.__ecc_bits

    @ecc_bits.setter
    def ecc_bits(self, bits: int) -> None:
        """Сетер кількості ECC-бітів із валідацією."""
        if not isinstance(bits, int) or isinstance(bits, bool):
            raise TypeError("Кількість ECC-бітів повинна бути цілим числом.")
        if bits <= 0:
            raise ValueError("Кількість ECC-бітів повинна бути додатною.")
        self.__ecc_bits = bits

    def __repr__(self) -> str:
        """Перевизначений технічний вивід для ECCRAMModule."""
        return (
            f"ECCRAMModule(module_id='{self.module_id}', "
            f"capacity_gb={self.capacity_gb}, "
            f"frequency_mhz={self.frequency_mhz}, "
            f"ecc_bits={self.__ecc_bits}, "
            f"samples_count={len(self)})"
        )

    def __str__(self) -> str:
        """Розширене користувацьке представлення з параметрами ECC."""
        base_info = super().__str__()
        return f"{base_info} | ECC: {self.__ecc_bits} біт"