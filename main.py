import numpy as np


def square_of_array(array):
    return array ** 2


def rows_and_columns_sums(array):
    sums_of_rows = np.sum(array, axis=1)
    sums_of_columns = np.sum(array, axis=0)
    return sums_of_rows, sums_of_columns


def count_negative_under_main_diagonal(array):
    new_array = np.tril(array, -1)
    return (new_array < 0).sum()


def get_column_with_max_sum(array):
    sums_of_columns = np.sum(array, axis=0)
    index_of_max_column = np.argmax(sums_of_columns)
    return index_of_max_column, array[:, index_of_max_column]


def delete_column_with_max_element(array):
    shape_of_array = array.shape
    index_of_max_element = np.argmax(array)
    row, column = np.unravel_index(index_of_max_element, shape_of_array)
    return np.delete(array, column, axis=1)


def input_shape():
    input_parts = input(
        "Введите высоту и ширину массива через запятую: ").strip().split(",")
    if len(input_parts) != 2:
        raise ValueError("Ошибка. Введите два целых числа через запятую")
    rows, columns = map(int, input_parts)
    return rows, columns


def get_array(rows, columns):
    while (way_of_creating := input(
        f"{'-' * 50}\n"
        f"Выберите как создать массив\n"
        f"1. Вручную\n"
        f"2. Автоматически\n"
        f"0. Назад\n"
        f"{'-' * 50}\n"
    )).strip() != "0":

        match way_of_creating:
            case "1":
                array = np.zeros(shape=(rows, columns), dtype=int)
                for row in range(rows):
                    for column in range(columns):
                        while True:
                            try:
                                array[row, column] = int(input(
                                    f"Введите элемент с индексом "
                                    f"({row + 1}, {column + 1}): "))
                                break
                            except ValueError:
                                print("Ошибка: введите целое число.")
                print(f"Создан массив: \n"
                      f"{array}")
                return array

            case "2":
                array = np.random.randint(0, 101, size=(rows, columns))
                print(f"Создан массив: \n"
                      f"{array}")
                return array

            case _:
                print("Ошибка. Введите целое число от 1 до 2")


def run_functions(array):
    while (function_number := input(
        f"{'-' * 50}\n"
        f"Меню выполнения функций\n"
        f"1. Возведение элементов массива в квадрат\n"
        f"2. Вычисление суммы элементов каждого столбца и строки\n"
        f"3. Поиск количества отрицательных элементов ниже главной диагонали\n"
        f"4. Поиск столбца с наибольшей суммой элементов\n"
        f"5. Удаление столбца, в котором находится максимальный элемент\n"
        f"0. Назад\n"
        f"{'-' * 50}\n"
    ).strip()) != "0":

        match function_number:
            case "1":
                print(f"Результат:\n"
                      f"{square_of_array(array)}")
                while input("0. Назад\n") != "0":
                    continue

            case "2":
                rows_sum, columns_sum = rows_and_columns_sums(array)
                for n, row_sum in enumerate(rows_sum):
                    print(f"Сумма строки {n + 1}: {row_sum}")
                for n, column_sum in enumerate(columns_sum):
                    print(f"Сумма столбца {n + 1}: {column_sum}")
                while input("0. Назад\n") != "0":
                    continue

            case "3":
                print(f"Результат:\n"
                      f"Найдено отрицательных элементов ниже главной диагонали:"
                      f" {count_negative_under_main_diagonal(array)}")
                while input("0. Назад\n") != "0":
                    continue

            case "4":
                column_number, column = get_column_with_max_sum(array)
                print(f"Результат:\n"
                      f"Элементы {column_number + 1}-го столбца"
                      f" имеют максимальную сумму. Его элементы:\n"
                      f"{column}")
                while input("0. Назад\n") != "0":
                    continue

            case "5":
                print(f"Результат:\n"
                      f"Массив без столбца, содержащего максимальный элемент:\n"
                      f"{delete_column_with_max_element(array)}")
                while input("0. Назад\n") != "0":
                    continue
            case _:
                print("Ошибка. Введите целое число от 1 до 5.")


def run_menu():
    rows, columns = 0, 0
    array = None

    while (user_input := input(
        f"{'-' * 50}\n"
        f"Меню\n"
        f"1. Ввод размера массива\n"
        f"2. Создание массива\n"
        f"3. Просмотр созданного массива\n"
        f"4. Выполнение функций\n"
        f"0. Выход\n"
        f"{'-' * 50}\n"
    ).strip()) != "0":

        match user_input:
            case "1":
                try:
                    new_rows, new_columns = input_shape()
                    if new_rows <= 0 or new_columns <= 0:
                        raise ValueError(
                            "Количество строк и столбцов должно быть больше 0"
                        )
                    rows, columns = new_rows, new_columns
                    print(f"Введена размерность массива: {rows} x {columns}")
                except ValueError as e:
                    print(e)

            case "2":
                if rows == 0 or columns == 0:
                    print("Размерность массива не введена.")
                else:
                    new_array = get_array(rows, columns)
                    if new_array is not None:
                        array = new_array
                    else:
                        print("Создание нового массива отменено.")

            case "3":
                if array is not None:
                    print(f"Текущий массив: \n"
                          f"{array}")
                else:
                    print("Нет созданного массива.")

            case "4":
                if array is not None:
                    run_functions(array)
                else:
                    print("Нет созданного массива.")

            case _:
                print("Ошибка. Введите целое число от 1 до 4")


def main():
    run_menu()


if __name__ == "__main__":
    main()
