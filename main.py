from models.key import Key
from models.date import Date
from models.fio import FIO
from sort.quick_sort import quick_sort
from search.bin_search import binary_search_barrier, binary_search_table


def read_data_from_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        num = 0
        for line in file:
            if not line.strip():
                continue
            num += 1
            line_parts = line.strip().split()
            day, month, year, f, i, o = line_parts
            date = Date(int(day), int(month), int(year))
            fio = FIO(f, i, o)
            key = Key(date, fio, num)
            yield key


def save_in_newFile(array_to_save: list[Key], filepath: str, filename: str = "out.txt"):
    with open(f"{filepath}/{filename}", "w", encoding="utf-8") as file:
        for item in array_to_save:
            file.write(f"{item}\n")


def input_search_key():
    print("Пример: 15 03 2024 Иванов Петр Сидорович")
    parts = input("Введите дату и ФИО: ").split()
    day, month, year, f, i, o = parts
    day = int(day)
    month = int(month)
    year = int(year)
    return Key(Date(day, month, year), FIO(f, i, o), 0)

if __name__ == "__main__":
     DATA_for_sort = list(read_data_from_file("static/input/input_10.txt"))
     sorted_DATA = quick_sort(DATA_for_sort)
     # save_in_newFile(sorted_DATA, "static/out/", filename="out.txt")

     search_key = input_search_key()

     result_barrier = binary_search_barrier(sorted_DATA, search_key)
     result_table = binary_search_table(sorted_DATA, search_key)

     print(f"\nБинарный поиск с барьером: {result_barrier}")
     print(f"Однородный поиск с таблицей: {result_table}")



