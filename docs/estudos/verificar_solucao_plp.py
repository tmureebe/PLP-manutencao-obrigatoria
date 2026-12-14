#!/usr/bin/env python3
"""Reproduz a solução da instância do Apêndice A de PLP_formalizacao_teoria_dos_jogos.tex.

Uso: python3 verificar_solucao_plp.py
Requer apenas a biblioteca padrão. A aritmética é racional até a impressão.
A prova de exaustividade dos equilíbrios está no PDF da solução.
"""
from fractions import Fraction as R
from itertools import product
from typing import NamedTuple
from functools import lru_cache

BITS = (0, 1)
CHOQUES = (-1, 1)
MEIO = R(1, 2)
DELTA = R('0.95')


class Valor(NamedTuple):
    P: R
    O: R
    G: R
    W: R
    rede: R
    novo: R
    passivo: R


def mistura(p, a, b):
    return Valor(*(u + p * (v - u) for u, v in zip(a, b)))


def exibir(*numeros):
    return '  '.join(f'{float(x):.10f}' for x in numeros)


def folha(x, g, y, h, s, j, c, k, e):
    """Valores brutos. h=1 indica H. j,k=1 indicam (1,3). c,e=1 indicam corte.
    O custo do processo, a auditoria e as perdas por detecção entram depois.
    """
    a, b = 2 - max(y-1, 0), 0
    Q = [5 * (y > 0) * (1 - R(a, 4))]
    S = [5 - 2*x - y]
    Risco = [0]
    rede, novo = [], []
    for t, (z, corte) in enumerate(((j, c), (k, e), (0, 0), (0, 0)), 1):
        m = 1 + h + (s if t == 1 else 0)
        u = 2 - z - (1-x)*corte
        v = (min(2+z, 1+m+b)-corte)*x
        a += 1 - max(u-1, 0)
        b += m*x - max(v-1, 0)
        assert min(a, b, u, v, 4-u-v) >= 0
        rede.append((u > 0)*max(0, 1-R(a, 4)))
        novo.append((v > 0)*max(0, 1-R(b, 4)))
        Q.append(5*rede[-1] + 4*novo[-1])
        S.append(4-u-v)
        Risco.append(g*(1-novo[-1]))

    def valor(d, w, beta, gamma, rho):
        return (sum(d**t*(w*(Q[t]+S[t]) + gamma*S[t] - rho*Risco[t])
                    for t in range(5)) - 2*d**4*w*(a+b) + beta*x)

    def indice(q):
        return (sum(DELTA**t*v for t, v in enumerate(q, 1)) /
                sum(DELTA**t for t in range(1, 5)))

    return Valor(valor(R('.7'), R('.2'), 4, 0, MEIO),
                 valor(R('.9'), 1, 1, R('.2'), 1),
                 valor(R('.85'), R('.6'), 0, R('.8'), 1),
                 valor(DELTA, 1, 0, 0, 0), indice(rede), indice(novo), a+b)


# Linhas L-, L+, H-, H+. Colunas Ac=0, Ac=1, Dc=0, Dc=1.
EMPATE = ('0000', '1101', '1111', '0010')
margens = {}


def registrar(nome, valor):
    margens[nome] = min(margens.get(nome, valor), valor)


@lru_cache(None)
def ano1(x, g, y, h, s, j):
    """Comparações em todas as histórias. Devolve extremos após G no ano 1."""
    por_corte = []
    for c in BITS:
        opcoes = []
        for k in range(x+1):
            cheio, curto = (folha(x, g, y, h, s, j, c, k, e) for e in BITS)
            perde = x and h and s == 1 and j == 0 and c and k == 0
            assert (curto.G > cheio.G) == bool(perde) and cheio.G != curto.G
            registrar('G2 |diferença|', abs(cheio.G-curto.G))
            opcoes.append(curto if perde else cheio)
        if x:
            dif = opcoes[0].O - opcoes[1].O
            empate = g and EMPATE[2*h + int(s == 1)][2*j+c] == '1'
            assert dif >= 0 and (dif == 0) == bool(empate)
            if empate:
                a, b = opcoes
                assert b.W-a.W == -R('.6435953125')
                assert b.G-a.G == R('.185863125')
                assert b.P-a.P == R('.0804825')
                assert b.passivo == a.passivo
            else:
                registrar('O2 fora de empate', dif)
        por_corte.append([v for v in opcoes if v.O == max(q.O for q in opcoes)])
    cortar = int(x and not g and h and s == 1 and j == 0)
    # Todos os desempates, mesmo os que mudam com o exame ou o corte.
    for melhor, pior in product(por_corte[cortar], por_corte[1-cortar]):
        assert melhor.G > pior.G
        registrar('G1 |diferença|', melhor.G-pior.G)
    return por_corte[cortar]


def antes(x, g, y, h, j, desempate=0):
    return mistura(MEIO, *(ano1(x, g, y, h, s, j)[-desempate] for s in CHOQUES))


def testar():
    # Mesmo variando a decisão de O2 após a auditoria, C prefere apurar
    # exatamente os estudos distorcidos. Em N e B não há empate em O2.
    assert R('.2')*R('.6435953125') < DELTA*min(R('.6'), R('1.4'))
    for x in BITS:
        for g in range(x+1):
            for d in range(1+x+g, 4):
                for h in range(x+1):
                    for y in (0, d):
                        if x:
                            dif = antes(x,g,y,h,0).O-antes(x,g,y,h,1).O
                            assert dif > 0
                            registrar('O1', dif)
                    dif = antes(x,g,d,h,0).G-antes(x,g,0,h,0,1).G
                    assert dif > 0
                    registrar('G0', dif)
                    if d != 3:
                        dif = antes(x,g,3,h,0).O-antes(x,g,d,h,0).O
                        assert dif > 0
                        registrar('O0 dotação', dif)
    print('Menores margens estritas nas comparações das continuações')
    for k, v in margens.items():
        print(k, exibir(v))


def principal():
    testar()
    base = antes(0,0,3,0,0)
    assert base.W == R('31.67066875') and base.O == R('30.30374')
    print('\nP, O, G, W, rede, novo, passivo. Sem expansão:', exibir(*base))
    cortes = []
    ganhos_L = {}
    for g in BITS:
        l, h = (antes(1,g,3,i,0) for i in BITS)
        print('\nPublicação g =', g)
        print('L', exibir(*l))
        print('H', exibir(*h))
        p = (l.O-base.O)/(l.O-h.O)
        cortes.append(p)
        assert 0 < p < R('0.2')
        b = p/(1-p)
        custo = MEIO if g else R('.2')
        massa = (1+b)/2
        print('Posterior crítico, frequência de envio de H, massa:', exibir(p,b,massa))
        print('u v | ganho L, ganho H, renda L, aprovação L, aprovação H, total, '
              'rede, novo, passivo, W, delta W, desvios, custo processual')
        ganhos_L[g] = []
        for u, v in product(range(g+1), repeat=2):
            baixo = antes(1,g,3,0,0,u)
            alto = antes(1,g,3,1,0,v)
            gl = baixo.P-base.P
            gh = alto.P-base.P-g*R('1.4')
            if g:
                # F_H dá ao tipo H ganho maior que ao tipo L para qualquer empate.
                assert alto.P-base.P > baixo.P-base.P-R('1.4')
            assert gl > gh > custo
            alpha = custo/gh
            renda_l = gl*alpha-custo
            ganhos_L[g].append(renda_l)
            assert renda_l > 0 and alpha*gh-custo == 0
            w = mistura(p, baixo, alto)
            z = alpha*massa
            desvios = z*p
            liquido = w.W-base.W-g*DELTA*R('.6')*p
            dw = z*liquido-massa*custo
            fim = mistura(z, base, w)
            assert fim.W-g*DELTA*R('.6')*desvios-massa*custo == base.W+dw
            assert dw < 0
            print(u, v, '|', exibir(gl,gh,renda_l,alpha,b*alpha,z,
                                    fim.rede,fim.novo,fim.passivo,base.W+dw,dw,
                                    desvios,massa*custo))
            print('  Ganho social por aprovação, líquido da apuração:',exibir(liquido))
            if g:
                fcrit = (alto.P-base.P-liquido)/R('.7')
                print('  Perda crítica e delta W para phi=2,5 e 3:', exibir(
                    fcrit, *(massa*custo*(liquido/(alto.P-base.P-R('.7')*f)-1)
                             for f in (R('2.5'),3))))
                assert 2 < fcrit < 3 and alto.P-base.P-R('.7')*3 > custo
    assert cortes[1] < cortes[0] < MEIO
    assert min(ganhos_L[1]) > max(ganhos_L[0])
    print('\nVerificações concluídas.')


if __name__ == '__main__':
    principal()
