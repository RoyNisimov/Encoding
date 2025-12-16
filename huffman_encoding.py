
class Huffman:

    def __init__(self):
        ...

    @staticmethod
    def encode(s: str):
        d = {}
        for c in s:
            if c not in d:
                d[c] = 0
            d[c] += 1

        l = []
        for k in d.keys():
            l.append((k, d[k]))
        l = sorted(l, key=lambda o: o[1])

        while len(l) > 1:
            f = l.pop(0)
            se = l.pop(0)
            l.append(((se[0], f[0]), se[1] + f[1]))
            l = sorted(l, key=lambda o: o[1])

        l = l[0][0]

        def assign_value(r, t, p=""):
            if len(r) == 1:
                if r == t:
                    return p
                return ""
            l = assign_value(r[0], t, p+"0")
            r = assign_value(r[1], t, p+"1")
            if l != "":
                return l
            if r != "":
                return r
            return ""

        hTable = {}
        tree = {}
        for k in d.keys():
            value_assigned = assign_value(l, k)
            hTable[k] = value_assigned
            tree[value_assigned] = k

        new_s = ""
        for c in s:
            new_s += hTable[c]
        return new_s, tree

    @staticmethod
    def decode(s: str, d: dict):
        new_s = ""
        cur = ""
        for c in s:
            cur += c
            if cur in d.keys():
                new_s += d[cur]
                cur = ""
        return new_s

    @staticmethod
    def encode_bytes(s: bytes):
        d = {}
        for c in s:
            if c not in d:
                d[c] = 0
            d[c] += 1

        l = []
        for k in d.keys():
            l.append((k, d[k]))
        l = sorted(l, key=lambda o: o[1])

        while len(l) > 1:
            f = l.pop(0)
            se = l.pop(0)
            l.append(((se[0], f[0]), se[1] + f[1]))
            l = sorted(l, key=lambda o: o[1])

        l = l[0][0]

        def assign_value(r, t, p=""):
            if isinstance(r, int):
                if r == t:
                    return p
                return ""
            l = assign_value(r[0], t, p + "0")
            r = assign_value(r[1], t, p + "1")
            if l != "":
                return l
            if r != "":
                return r
            return ""

        hTable = {}
        tree = {}
        for k in d.keys():
            value_assigned = assign_value(l, k)
            hTable[k] = value_assigned
            tree[value_assigned] = k

        new_s = ""
        for c in s:
            new_s += hTable[c]
        return new_s, tree

    @staticmethod
    def decode_bytes(s: str, d: dict):
        new_s = b""
        cur = ""
        for c in s:
            cur += c
            if cur in d.keys():
                new_s += int.to_bytes(d[cur], 1, "little")
                cur = ""
        return new_s

if __name__ == '__main__':
    s = b"AABCBAD\x00\x25\xff\x25"
    encoded_str, tree = Huffman.encode_bytes(s)
    print(encoded_str)
    print(tree)
    print(Huffman.decode_bytes(encoded_str, tree))

