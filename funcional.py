from collections import namedtuple
from functools import reduce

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

def criar_calculadora(aliquota_padrao):
    if aliquota_padrao < 0:
        raise ValueError("A alíquota não pode ser negativa")

    def calcular(item):
        if item.categoria == "cesta_basica":
            taxa = 0.0
        elif item.categoria == "reduzido":
            taxa = aliquota_padrao * 0.40
        elif item.categoria == "padrao":
            taxa = aliquota_padrao
        else:
            raise ValueError("Categoria inválida")

        imposto = round(item.preco * taxa, 2)
        return round(imposto * item.quantidade, 2)

    return calcular

def compor(*funcoes):
    return reduce(
        lambda acumulada, funcao:
            lambda x, acumulada=acumulada, funcao=funcao:
                acumulada(funcao(x)),
        funcoes,
        lambda x: x
    )

def gerar_relatorio(itens):
    def total_categoria(categoria):
        return round(
            sum(
                map(
                    lambda item: item.preco * item.quantidade
                    + imposto_item(item),
                    filter(
                        lambda item: item.categoria == categoria,
                        itens
                    )
                )
            ),
            2
        )

    return {
        "por_categoria": {
            "cesta_basica": total_categoria("cesta_basica"),
            "reduzido": total_categoria("reduzido"),
            "padrao": total_categoria("padrao")
        },
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens)
    }