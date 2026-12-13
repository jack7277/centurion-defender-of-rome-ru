# reloc_strings.py — перенос 7 укороченных строк OVL0 в статически свободный нулевой ран
# файла 0x14F86..0x1508B (ds 0x9B86.., загруженная область, вне BSS/кармана).
# Механизм ссылок: LE16 V = офсет - 0xB400; позиции ссылок проверены по контексту
# (mov imm16 в коде, таблицы указателей в данных) — см. analysis/reports/open_q1_q3.md.
# Старые слоты обнуляются при сборке; ссылки переписываются на новые офсеты.
RELOC = [
    dict(id='0358', old_key=0x10614, new_key=0x14F86, old_zero=11,
         ovl0_refs=[0x1065C, 0x1065E, 0x10664], kernel_refs=[]),
    dict(id='0390', old_key=0x10C7A, new_key=0x14F97, old_zero=7,
         ovl0_refs=[], kernel_refs=[0x708B]),
    dict(id='0724', old_key=0x1412B, new_key=0x14F9F, old_zero=5,
         ovl0_refs=[0x80BA], kernel_refs=[]),
    dict(id='0730', old_key=0x14199, new_key=0x14FA8, old_zero=5,
         ovl0_refs=[0x81A1], kernel_refs=[]),
    dict(id='0732', old_key=0x141B2, new_key=0x14FB1, old_zero=6,
         ovl0_refs=[0x81D9], kernel_refs=[]),
    dict(id='0218', old_key=0xF0C6,  new_key=0x14FBA, old_zero=9,
         ovl0_refs=[], kernel_refs=[0x4AE4]),
    dict(id='0130', old_key=0xCAA4,  new_key=0x14FC5, old_zero=13,
         ovl0_refs=[0xCE1C], kernel_refs=[]),
]

def old_v(r): return r['old_key'] - 0xB400
def new_v(r): return r['new_key'] - 0xB400
