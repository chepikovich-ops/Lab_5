import re

big_list = big_list = [
    {1: "AB12!@"}, {2: "XY34#$"}, {3: "ZZ56%^"}, {4: "BC78&*"}, {5: "DF90(+"},
    {6: "AB13!?"}, {7: "XY35+="}, {8: "ZZ57-_"}, {9: "BC79[]{}"}, {10: "DF91;:"},
    {11: "KL22!@"}, {12: "MN33#$"}, {13: "OP44%^"}, {14: "QR55&*"}, {15: "ST66(+"},
    {16: "KL23!?"}, {17: "MN34+="}, {18: "OP45-_"}, {19: "QR56[]{}"}, {20: "ST67;:"},
    {21: "VA11!@"}, {22: "WB22#$"}, {23: "XC33%^"}, {24: "YD44&*"}, {25: "ZE55(+"},
    {26: "VA12!?"}, {27: "WB23+="}, {28: "XC34-_"}, {29: "YD45[]{}"}, {30: "ZE56;:"},
    {31: "JA10!@"}, {32: "KB20#$"}, {33: "LC30%^"}, {34: "MD40&*"}, {35: "NE50(+"},
    {36: "JA11!?"}, {37: "KB21+="}, {38: "LC31-_"}, {39: "MD41[]{}"}, {40: "NE51;:"},
    {41: "RA99!@"}, {42: "SA88#$"}, {43: "TA77%^"}, {44: "UA66&*"}, {45: "VA55(+"},
    {46: "RA98!?"}, {47: "SA87+="}, {48: "TA76-_"}, {49: "UA65[]{}"}, {50: "VA54;:"}
]
small_list = [
    {101: "AB12#$"},
    {102: "XY34!?"},
    {103: "ZZ56-="},
    {104: "BC78!@"},
    {105: "DF90%^"},
    {106: "QQ99!!"},
    {107: "WW88@@"},
    {108: "EE77##"},
    {109: "RR66$$"},
    {110: "TT55%%"}
]

def clean(data_list):
    pattern = re.compile(r'[^a-zA-Zа-яА-Я0-9]')
    for item in data_list:
        for key, value in item.items():
            if isinstance(value, str):
                cleaned = pattern.sub('', value)
                item[key] = cleaned.upper()
    return data_list

big_list = clean(big_list)
small_list = clean(small_list)

print(big_list)
print(small_list)
import difflib

def levenshtein(s1, s2):
    return int((1 - difflib.SequenceMatcher(None, s1, s2).ratio()) * max(len(s1), len(s2)))

# группируем большой список по префиксам
grouped_big = {}
for item in big_list:
    # берем первое значение в словаре
    val = str(list(item.values())[0])
    prefix = val[:2]
    if prefix not in grouped_big:
        grouped_big[prefix] = []
    grouped_big[prefix].append(item)
res = []
for small_item in small_list:
    # берем значение из маленького списка
    small_val = str(list(small_item.values())[0])
    small_prefix = small_val[:2]
    # сначала ищем только в нужной группе по префиксу
    if small_prefix in grouped_big:
        for big_item in grouped_big[small_prefix]:
            big_val = str(list(big_item.values())[0])
            if abs(len(small_val) - len(big_val)) < 2:
                if levenshtein(small_val, big_val) < 2:
                    # соединяем ключ из большого списка со значением из маленького
                    big_key = list(big_item.keys())[0]
                    res.append((big_key, small_val))
print("id из большого списка похожих значений на значения из маленького ")
for pair in res:
    print(f"{pair[0]} <> {pair[1]}")
