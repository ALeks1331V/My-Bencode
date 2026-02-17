import re

class Decoder:
    _INTEGER_START = b'i'
    _LIST_START = b'l'
    _DICT_START = b'd'
    _END = b'e'

    _INTEGER_PATTERN = re.compile(b'i(-?\\d+)e')
    _STRING_LENGTH_PATTERN = re.compile(b'(\\d+):')

    def _decode_integer(self, data: bytes):
        match = self._INTEGER_PATTERN.match(data)
        if not match:
            raise ValueError(f"Incorrect int number: {data[:20]!r}")
        value = int(match.group(1))
        return value, data[match.end():]
    def _decode_string(self,  data):
        match = self._STRING_LENGTH_PATTERN.match(data)
        if not match:
            raise ValueError(f"Некорректная строка (отсутствует длина): {data[:20]!r}")

        length = int(match.group(1))
        if length < 0:
            raise ValueError(f"Длина строки не может быть отрицательной: {length}")

        start = match.end()
        end = start + length
        if end > len(data):
            raise ValueError(f"Недостаточно данных для строки длиной {length} байт")

        return data[start:end], data[end:]

    def _decode_list(self,  data):
        elements = []
        rest = data[1:] 

        while not rest.startswith(self._END):
            if not rest:
                raise ValueError("Неожиданный конец данных при декодировании списка")
            element, rest = self._decode_next(rest)
            elements.append(element)

        return elements, rest[1:]  # Пропускаем 'e'

    def _decode_dict(self,  data):
        items = []
        rest = data[1:]
        last_key = None

        while not rest.startswith(self._END):
            if not rest:
                raise ValueError("Неожиданный конец данных при декодировании словаря")
            
            # Ключ должен быть строкой
            if not rest[:1].isdigit():
                raise ValueError(f"Ключ словаря должен быть строкой, получено: {rest[:20]!r}")
            
            key, rest = self._decode_string(rest)
            if not isinstance(key, bytes):
                raise ValueError(f"Ключ словаря должен быть байтовой строкой, получен тип: {type(key)}")

            value, rest = self._decode_next(rest)
            items.append((key, value))

        return dict(items), rest[1:]  # Пропускаем 'e'

    def _decode_next(self,  data):
        if not data:
            raise ValueError("Пустые входные данные")

        first_byte = data[:1]

        if first_byte == self._INTEGER_START:
            return self._decode_integer(data)
        elif first_byte == self._LIST_START:
            return self._decode_list(data)
        elif first_byte == self._DICT_START:
            return self._decode_dict(data)
        elif first_byte.isdigit():
            return self._decode_string(data)
        else:
            raise ValueError(f"Неизвестный тип данных: {first_byte!r} в {data[:20]!r}")

    def decode(self, bstr: bytes):
        if not isinstance(bstr, bytes):
            raise TypeError(f"Ожидались bytes, получено {type(bstr).__name__}")

        if not bstr:
            raise ValueError("Пустая входная строка")

        result, rest = self._decode_next(bstr)
        
        if rest:
            raise ValueError(
                f"Обнаружены лишние данные после декодирования: {rest[:30]!r}"
            )
        
        return result

if __name__ == '__main__':
    with open('.\\resources\\Adobe-Photoshop-2025.torrent', 'rb') as file:
        data = file.read()
        a = Decoder()
        result = a.decode(data)
        print('\nMy Result\n')
        print(result)



