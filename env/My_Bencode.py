import re

class Decoder:
    INTEGER_START_CHAR = b'i'
    LIST_START_CHAR = b'l'
    DICTIONARY_START_CHAR = b'd'
    END_CHAR = b'e'


    def decode(self, bstr):
        def __recursive_decode__(self, s):
            if s.startswith(self.INTEGER_START_CHAR):
                match = re.match(b'i(-?\\d+)e', s) # Минус если есть и одна или более цифр
                return int(match.group(1)), s[len(match.group(1))+2:]
            elif s.startswith(self.LIST_START_CHAR) or s.startswith(self.DICTIONARY_START_CHAR):
                l = []
                rest = s[1:]
                while not rest.startswith('e'):
                    current, rest = __recursive_decode__(rest)
                    l.append(current)
                rest = rest[1:]
                if s.startswith('l'):
                    return l, rest
                else:
                    return {i: j for i, j in zip(l[::2], l[1::2])}, rest
            elif 

        print(type(bstr), '\n')
        print(bstr[:700], '\n\n')
        current, rest = __recursive_decode__(bstr)


'''    def decode_first(s):
        elif any(s.startswith(i.encode()) for i in string.digits):
            m = re.match(b"(\\d+):", s)
            length = int(m.group(1))
            rest_i = m.span()[1]
            start = rest_i
            end = rest_i + length
            return s[start:end], s[end:]
        else:
            raise ValueError("Malformed input.")

    if isinstance(s, str):
        s = s.encode("ascii")

    ret, rest = decode_first(s)
    if rest:
        raise ValueError("Malformed input.")
    return ret'''
            

with open('.\\resources\\Adobe-Photoshop-2025.torrent', 'rb') as file:
    data = file.read()
    Decoder(data).decode(data)