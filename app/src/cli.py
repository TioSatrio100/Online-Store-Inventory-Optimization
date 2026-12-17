import argparse
import json
import sys

from .solver import solve


def print_result(approach, result):
    print(f"Подход: {approach}")
    print("\n--- Непрерывное решение ---")
    print(f"Точка перезаказа s: {result['s']:.2f} шт.")
    print(f"Размер партии Q: {result['Q']:.2f} шт.")
    print(f"Затраты F: {result['F']:.0f} руб./год")
    print("\n--- Целое решение ---")
    print(f"Точка перезаказа s: {result['s_int']} шт.")
    print(f"Размер партии Q: {result['Q_int']} шт.")
    print(f"Затраты F: {result['F_int']:.0f} руб./год")
    print(f"Склад: {'выполнено' if result['warehouse_ok'] else 'нарушено'}")
    print(f"Сервис: {'выполнено' if result['service_ok'] else 'нарушено'}")
    print("\n--- Расчёт ---")
    print(f"Число итераций: {result['iterations']}")
    print(f"Сходимость: {'да' if result['converged'] else 'нет'}")
    print(f"Время расчёта: {result['time_sec']:.4f} сек.")


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Выбор размера заказа и страхового запаса")
    parser.add_argument("input", help="Входной JSON-файл")
    parser.add_argument("--approach", choices=["expected", "guaranteed"],
                        help="Подход к случайному спросу (переопределяет файл)")
    parser.add_argument("--output", help="Файл для сохранения результата")
    args = parser.parse_args(argv)

    try:
        with open(args.input, encoding="utf-8") as file:
            params = json.load(file)
        if not isinstance(params, dict):
            raise ValueError("Ожидается JSON-объект")
        if args.approach:
            params["approach"] = args.approach
        result = solve(params)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}")
        return 1

    print_result(params.get("approach", "expected"), result)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as file:
            json.dump(result, file, ensure_ascii=False, indent=2)
        print(f"\nРезультат сохранён: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
