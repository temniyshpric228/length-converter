#!/usr/bin/env python3
"""
Конвертер единиц длины
"""

import sys
import re


class LengthConverter:
    CONVERSION_FACTORS = {
        'мм': 0.001,
        'см': 0.01,
        'м': 1.0,
        'км': 1000.0,
        'дюйм': 0.0254,
        'фут': 0.3048,
        'ярд': 0.9144,
        'миля': 1609.344,
    }

    ALIASES = {
        'миллиметр': 'мм', 'миллиметров': 'мм',
        'сантиметр': 'см', 'сантиметров': 'см',
        'метр': 'м', 'метров': 'м',
        'километр': 'км', 'километров': 'км',
        'inch': 'дюйм', 'inches': 'дюйм',
        'foot': 'фут', 'feet': 'фут',
        'yard': 'ярд', 'yards': 'ярд',
        'mile': 'миля', 'miles': 'миля',
    }

    @classmethod
    def normalize_unit(cls, unit):
        unit_lower = unit.lower().strip()
        if unit_lower in cls.CONVERSION_FACTORS:
            return unit_lower
        if unit_lower in cls.ALIASES:
            return cls.ALIASES[unit_lower]
        return None

    @classmethod
    def convert(cls, value, from_unit, to_unit):
        from_unit_norm = cls.normalize_unit(from_unit)
        to_unit_norm = cls.normalize_unit(to_unit)
        if from_unit_norm is None or to_unit_norm is None:
            return None
        meters = value * cls.CONVERSION_FACTORS[from_unit_norm]
        result = meters / cls.CONVERSION_FACTORS[to_unit_norm]
        return round(result, 6)

    @staticmethod
    def show_help():
        print("\n" + "=" * 50)
        print("КОНВЕРТЕР ЕДИНИЦ ДЛИНЫ")
        print("=" * 50)
        print("\nПримеры:")
        print("  5 км в мили")
        print("  100 см в дюймы")
        print("  3 фута в метры")
        print("\nДоступные единицы:")
        print("  мм, см, м, км, дюйм, фут, ярд, миля")
        print("\nКоманды:")
        print("  справка - помощь")
        print("  выход - завершить")
        print("=" * 50 + "\n")


def main():
    print("\nКонвертер единиц длины запущен")
    print('Введите "справка" для помощи, "выход" для выхода\n')

    while True:
        try:
            user_input = input(">>> ").strip()

            if user_input.lower() in ['выход', 'exit', 'q']:
                print("До свидания!")
                break

            if user_input.lower() in ['справка', 'help']:
                LengthConverter.show_help()
                continue

            parts = user_input.split()

            if len(parts) < 4 or parts[2] not in ['в', 'to']:
                print("Ошибка! Используйте формат: число единица в единица")
                print('Пример: 5 км в мили')
                continue

            try:
                value = float(parts[0])
            except ValueError:
                print(f"Ошибка: '{parts[0]}' - это не число")
                continue

            from_unit = parts[1]
            to_unit = parts[3]

            result = LengthConverter.convert(value, from_unit, to_unit)

            if result is not None:
                print(f"\n{value} {from_unit} = {result} {to_unit}\n")
            else:
                print("Ошибка: неизвестная единица измерения")
                print('Введите "справка" для списка единиц')

        except KeyboardInterrupt:
            print("\n\nДо свидания!")
            break
        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()