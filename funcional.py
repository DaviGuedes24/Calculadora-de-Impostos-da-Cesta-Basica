from collections import namedtuple

ALIQUOTA_PADRAO = 0.25

ALIQUOTAS = {
    "cesta_basica": 0.0,
    "reduzido": 0.10,
    "padrao": 0.25
}

Item = namedtuple(
    "Item",
    ["nome", "preco", "categoria", "quantidade"],
    defaults=[1]
)

def aliquota(categoria):
    if categoria not in ALIQUOTAS:
        raise ValueError(f"categoria invalida: {categoria}")

    return ALIQUOTAS[categoria]

def imposto_item(item):
    imposto_unitario = round(item.preco * aliquota(item.categoria), 2)
    return round(imposto_unitario * item.quantidade, 2)

def total_impostos(itens):
    return round(sum(map(imposto_item, itens)), 2)

def total_compra(itens):
    return round(
        sum(item.preco * item.quantidade for item in itens) 
        + total_impostos(itens),
        2
    )

def filtrar_por_categoria(itens, categoria):
    return list(filter(lambda item: item.categoria == categoria, itens))

def ordenar_por_preco(itens, decrescente=False):
    return sorted(
        itens,
        key=lambda item: item.preco,
        reverse=decrescente
    )

def economia_total(itens):
    imposto_padrao = sum(
        map(
            lambda item: round(
                round(item.preco * ALIQUOTA_PADRAO, 2) * item.quantidade,
                2
            ),
            itens
        )
    )

    return round(imposto_padrao - total_impostos(itens), 2)