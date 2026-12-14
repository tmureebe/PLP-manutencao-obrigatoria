#!/usr/bin/env python3
"""Confere os exemplos do artigo de expansão e manutenção de ativos públicos.

Execute com python3 verificar_resultados_gerais.py (sem a opção -O).
Só usa a biblioteca padrão. Os testes são finitos e complementam as provas.
"""
from fractions import Fraction as R
from functools import lru_cache
from itertools import product

if not __debug__:
    raise SystemExit("Execute sem -O para habilitar as verificações.")

ZERO, UM, MEIO = R(0), R(1), R(1, 2)
T, K, V0, ORCAMENTO = 4, 20, 4, 7
CUSTO, BENEFICIO, EXAME = MEIO, 2, R(1, 4)
TIPOS = (0, 1)  # 0 representa custo baixo, 1 representa custo alto


def operacao(y, demanda, o, limite):
    """Equações (5) e (6), com demanda incluindo as pendências anteriores."""
    assert 0 <= y <= o + demanda
    pendencia = demanda - max(0, y - o)
    q = min(UM, R(y, o)) * max(ZERO, UM - R(pendencia, limite))
    assert (q == 1) == (y == o + demanda)
    return pendencia, q


def testar_pendencias():
    # A cada ano guardamos todos os estoques alcançáveis por gastos admissíveis.
    n = 0
    for inicial in range(3):
        for dados in product(product(range(3), range(4)), repeat=3):
            possiveis = {inicial}
            diferencas = []
            for t, (manutencao, dotacao) in enumerate(dados):
                diferencas.append(manutencao - max(dotacao - 1, 0))
                if t == 0:
                    diferencas[0] += inicial
                possiveis = {estoque + manutencao - max(y - 1, 0)
                             for estoque in possiveis
                             for y in range(min(dotacao, 1 + estoque + manutencao) + 1)}
                sufixos = [sum(diferencas[i:]) for i in range(t + 1)]
                assert min(possiveis) == max([0] + sufixos)
                assert (0 in possiveis) == all(r <= 0 for r in sufixos)
                n += 1
    return n


def testar_gasto_final():
    n = 0
    for o, demanda, d, limite in product(range(1, 4), range(5), range(9), range(1, 6)):
        w = min(d, o + demanda)
        candidatos = {0, min(o, w), w}
        dados = [operacao(y, demanda, o, limite) for y in range(w + 1)]
        for b, c in product((0, 1, 2), (0, 1, 2, 5)):
            extremos = (0, 0)
            for A in (0, 1, 3, 5):
                f = [A*q + b*(demanda - atraso) - c*y
                     for y, (atraso, q) in enumerate(dados)]
                melhor = max(f)
                otimos = [y for y, valor in enumerate(f) if valor == melhor]
                assert melhor == max(f[y] for y in candidatos)
                if all(f[w] > f[y] for y in candidatos - {w}):
                    assert otimos == [w]
                if c > max(R(A, o), b + R(A, limite)):
                    assert otimos == [0]
                assert min(otimos) >= extremos[0] and max(otimos) >= extremos[1]
                extremos = min(otimos), max(otimos)
                n += 1
    return n


@lru_cache(None)
def futuro(v1, compra, tipo, ano, antigo, novo):
    """Indução retroativa com descontos privados iguais a 1 e custo terminal zero.

    Para cada dotação, o gestor compara todos os gastos. Cada par admissível
    de gastos também é alcançável com uma dotação igual a ele. A autoridade
    de mesmas preferências pode reservar os máximos de todos os tipos.
    O retorno discrimina os valores ano a ano da continuação ótima.
    """
    if ano > T:
        return ()
    n0, n1 = 1 + antigo, compra * (1 + novo + tipo)
    assert n0 + n1 <= ORCAMENTO
    caminhos = {}
    for y0, y1 in product(range(n0 + 1), range(n1 + 1)):
        a0, q0 = operacao(y0, antigo, 1, 2)
        a1, q1 = operacao(y1, novo + compra * tipo, 1, T + 1)
        hoje = V0*q0 + v1*q1 + ORCAMENTO - y0 - y1
        caminhos[y0, y1] = (hoje,) + futuro(v1, compra, tipo, ano + 1, a0, a1)
    totais = {chave: sum(valor) for chave, valor in caminhos.items()}
    for (y0, y1), valor in totais.items():
        if y0:
            assert valor > totais[y0 - 1, y1]
        if y1:
            assert valor > totais[y0, y1 - 1]
    # A cobertura de custos máximos é viável mesmo antes de se conhecer o tipo.
    assert 2 + compra * (T + 1) <= ORCAMENTO
    return caminhos[n0, n1]


def trajetoria(J, regime, compra, tipo, v1):
    """Devolve None se a autorização viola o orçamento ou o mínimo de conservação."""
    teto = K + J - K*compra
    piso = (1 + regime)*compra
    if teto < piso:
        return None
    caminhos = {}
    for y in range(min(2, teto) + 1):
        atraso, q = operacao(y, 1, 1, 2)
        valor = V0*q + teto - y
        caminhos[y] = (valor,) + futuro(v1, compra, tipo, 1, atraso, 0)
    # O gestor prefere o máximo mesmo em dotações inesperadas.
    for y in range(1, len(caminhos)):
        assert sum(caminhos[y]) > sum(caminhos[y-1])
    return caminhos[max(caminhos)]


def testar_piso():
    print("Reserva impeditiva. V1, referência, minuta, diferença")
    for v1, efeito in ((6, 4), (7, 0), (8, -4)):
        anuais = []
        for tipo in TIPOS:
            recusa = trajetoria(1, 0, 0, tipo, v1)
            compra = trajetoria(1, 0, 1, tipo, v1)
            assert trajetoria(1, 1, 1, tipo, v1) is None
            assert recusa == trajetoria(1, 1, 0, tipo, v1)
            assert sum(compra) + 7 > sum(recusa)  # vale nos dois tipos
            assert sum(recusa) - sum(compra) == V0*MEIO + K + T*(1 + tipo - v1)
            anuais.append([r - c for r, c in zip(recusa, compra)])
        dif = [(a + b)*MEIO for a, b in zip(*anuais)]
        assert sum(recusa) == 63 and sum(dif) == efeito
        if v1 == 8:
            assert dif == [21, -R(11, 2), -R(13, 2), -R(13, 2), -R(13, 2)]
            assert sum(valor * MEIO**ano for ano, valor in enumerate(dif)) == R(493, 32)
        print(v1, sum(recusa) - efeito, sum(recusa), sum(dif))


def testar_estudos():
    v1 = R(25, 4)
    base = sum(trajetoria(2, 0, 0, 0, v1))
    ganho = []
    sinais = []
    for tipo in TIPOS:
        assert sum(trajetoria(2, 1, 0, tipo, v1)) == base
        compra = trajetoria(2, 1, 1, tipo, v1)
        assert compra == trajetoria(2, 0, 1, tipo, v1)
        ganho.append(sum(compra) - base)
        # Uma unidade é o mínimo reservado por qualquer autoridade ótima.
        sinais.append({(y, operacao(y, tipo, 1, T + 1)[1])
                       for y in range(1, 2 + tipo)})
    assert sinais[0].isdisjoint(sinais[1])
    assert 0 < EXAME < 1  # prêmio por detecção é 1
    assert ganho == [1, -3] and sum(ganho)*MEIO < 0
    t = ganho[0] / (ganho[0] - ganho[1])
    assert t == R(1, 4)
    print("Estudo. Perda, imitação, aprovação por pedido, chance total de compra, diferença")
    for perda, z, aprova, alvo in [
        (1, R(1, 3), MEIO, -R(17, 48)),
        (R(3, 2), ZERO, UM, R(1, 4)),
        (R(3, 2), R(2, 15), UM, ZERO),
        (R(3, 2), R(1, 3), UM, -R(3, 8)),
        (2, ZERO, UM, R(1, 4)),
    ]:
        # O decide após F_L. Em F_H não usado, a crença de custo alto é um.
        posterior = z / (1 + z)
        vantagem = (1 - posterior) * ganho[0] + posterior * ganho[1]
        assert vantagem >= 0 and (aprova == 1 or vantagem == 0)
        assert ganho[1] < 0
        total = ZERO
        for tipo, envia in ((0, UM), (1, z)):
            # Valores da retirada, de F_L e de F_H. O último é recusado.
            valor = aprova * (BENEFICIO - tipo * perda) - CUSTO
            if envia:
                assert valor >= max(ZERO, -CUSTO)
            if envia < 1:
                assert valor <= 0
            # Enumerar separadamente retirada, recusa e aprovação.
            total += MEIO * ((1 - envia)*base
                             + envia*(1 - aprova)*(base - CUSTO)
                             + envia*aprova*(base + ganho[tipo] - CUSTO - tipo*EXAME))
        assert total - base == alvo
        print(perda, z, aprova, (1 + z)*MEIO*aprova, total - base)


def testar_laudo():
    """Confere por ramos o caso de informação pública da Seção 16.2."""
    beta = R(9, 2)
    custos = [sum(trajetoria(1, 0, 0, t, 6)) - sum(trajetoria(1, 0, 1, t, 6))
              for t in TIPOS]
    assert custos == [2, 6]

    def efeitos_ramo(massas):
        # Um pedido gratuito que pode ser aceito atrai sempre ambos os tipos.
        # A compra com probabilidade intermediária exige indiferença.
        custo = sum(m*d for m, d in zip(massas, custos))
        assert custo != beta * sum(massas)
        efeitos = set()
        if beta * sum(massas) > custo:
            efeitos.add(custo)
        # Se ambos se retiram, uma crença pessimista pode sustentar a recusa.
        if beta <= max(custos):
            efeitos.add(ZERO)
        return efeitos

    favoravel = (R(3, 4), R(1, 4))
    ramos = [tuple(MEIO*p for p in ramo)
             for ramo in (favoravel, tuple(1-p for p in favoravel))]
    assert [m[1]/sum(m) for m in ramos] == [R(1, 4), R(3, 4)]
    com_laudo = {sum(par) for par in product(*(efeitos_ramo(m) for m in ramos))}
    sem_laudo = efeitos_ramo((MEIO, MEIO))
    assert com_laudo == {ZERO, R(3, 2)} and sem_laudo == {ZERO, R(4)}
    print("Efeitos com laudo público:", ", ".join(map(str, sorted(com_laudo))))
    print("Efeitos sem laudo público:", ", ".join(map(str, sorted(sem_laudo))))


if __name__ == "__main__":
    print("Verificações de passivo por ano:", testar_pendencias())
    print("Verificações de execução final:", testar_gasto_final())
    testar_piso()
    testar_estudos()
    testar_laudo()
    print("Conferências concluídas com aritmética exata.")
