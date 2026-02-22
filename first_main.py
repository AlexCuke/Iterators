class FlatIterator:

    def __init__(self, list_of_list):
        # Сохраняем список списков
        self.list_of_list = list_of_list
        # Индекс внешнего списка
        self.out_cursor = 0
        # Индекс внутреннего списка
        self.in_cursor = 0

    def __iter__(self):
        # Инициализируем или сбрасываем курсоры при начале итерации (по желанию)
        # В данном случае просто возвращаем self
        return self

    def __next__(self):
        # Цикл while нужен на случай, если внутри есть пустые списки,
        # которые нужно пропустить: [ ['a'], [], ['b'] ]
        while self.outer_cursor < len(self.list_of_list):
            # Проверяем, есть ли элементы в текущем вложенном списке
            if self.inner_cursor < len(self.list_of_list[self.out_cursor]):
                # Извлекаем элемент
                item = self.list_of_list[self.outer_cursor][self.in_cursor]
                # Сдвигаем внутренний указатель
                self.in_cursor += 1
                return item
            
            # Если элементы во внутреннем списке закончились, 
            # переходим к следующему внешнему списку
            self.out_cursor += 1
            # Сбрасываем внутренний указатель для нового списка
            self.in_cursor = 0
            
        # Если внешние списки закончились, вызываем исключение
        raise StopIteration

def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    print("Тест пройден успешно!")

if __name__ == '__main__':
    test_1()