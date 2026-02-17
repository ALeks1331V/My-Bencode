from itertools import chain

class Encoder:
    def encode(self, obj): 
        if isinstance(obj, bool):
            raise TypeError(f"Boolean values ​​are not supported: {obj}")
        elif isinstance(obj, int):
            return b"i" + str(obj).encode() + b"e"
        elif isinstance(obj, bytes):
            if len(obj) < 0:
                raise ValueError("The string length cannot be negative.")
            return str(len(obj)).encode() + b":" + obj
        
        elif isinstance(obj, str):
            return self.encode(obj.encode("utf-8"))
        
        elif isinstance(obj, list):
            return b"l" + b"".join(self.encode(item) for item in obj) + b"e"
        
        elif isinstance(obj, dict):
            for key in obj.keys():
                if not isinstance(key, (bytes, str)):
                    raise TypeError(
                        f"Dictionary keys must be bytes or str, "
                        f"received: {key!r} of type {type(key).__name__}"
                    )
            
            # Проверка значений (рекурсивная)
            for value in obj.values():
                if not isinstance(value, (int, bytes, str, list, dict)):
                    raise TypeError(
                        f"Unsupported dictionary value type: {type(value).__name__}"
                    )
            
            # Преобразование ключей в bytes и сортировка
            items = []
            for key, value in obj.items():
                key_bytes = key.encode('utf-8') if isinstance(key, str) else key
                items.append((key_bytes, value))
            
            items.sort(key=lambda x: x[0])  # Лексикографическая сортировка
            
            # Кодирование пар ключ-значение
            return b"d" + b"".join(chain.from_iterable(
                (self.encode(key), self.encode(value)) for key, value in items
            )) + b"e"
        
        else:
            raise TypeError(
                f"Supported types: int, bytes, str, list, dict; "
                f"received: {type(obj).__name__}"
            )

def encode(obj):
    encoder = Encoder()
    return encoder.encode(obj)