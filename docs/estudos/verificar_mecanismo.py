#!/usr/bin/env python3
"""Nota técnica do PLP alternativo. Execute com python3 verificar_mecanismo.py.
Sem dependências externas. A rotina folha reproduz a instância original.
Calcula ganhos brutos, restrições robustas, grade de amostragem e sensibilidades.
"""
from fractions import Fraction as R
from itertools import product
from typing import NamedTuple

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


def continua(x, y, h, s):
    """Com prioridade anual, a única dotação é (2,2x). Resolve G nos anos 2 e 1."""
    opcoes = []
    for c in BITS:
        u, v = [folha(x, x, y, h, s, 0, c, 0, e) for e in BITS]
        assert u.G != v.G
        assert (v.G > u.G) == bool(x and h and s == 1 and c)
        opcoes.append(max((u, v), key=lambda z: z.G))
    assert opcoes[0].G > opcoes[1].G
    return opcoes[0]


def valor(x, h):
    def dado_y(y):
        return mistura(MEIO, *(continua(x, y, h, s) for s in CHOQUES))
    for d in ((3,) if x else (1, 2, 3)):
        assert dado_y(d).G > dado_y(0).G
        if d < 3:
            assert dado_y(3).O > dado_y(d).O
    return dado_y(3)


def principal():
    base = valor(0, 0)
    l, h = (valor(1, i) for i in BITS)
    gl, gh, beneficio = l.P-base.P, h.P-base.P, l.W-base.W
    assert l.O > base.O > h.O
    assert l.rede == 1 and l.novo == R('0.875') and l.passivo == MEIO
    assert base.W == R('31.67066875') and beneficio == R('2.947065625')
    print('P, O, G, W bruto, rede, novo, passivo')
    for nome, v in zip(('Recusa', 'L', 'H'), (base, l, h)):
        print(nome, exibir(*v))
    print('Ganhos P(L), P(H), O(L), O(H), benefício social L')
    print(exibir(gl, gh, l.O-base.O, h.O-base.O, beneficio))
    k, c = R('.5'), R('.6')
    smin, dmin = R('.90'), R('.95')
    lim_l, lim_h = k/(smin*gl), (1-k/gh)/dmin
    print('Limiares de participação e dissuasão', exibir(lim_l, lim_h))
    print('Taxa, piso de P(L), teto de P(H), ganho social central, piso social, admissível')
    viaveis = []
    for i in range(21):
        p = R(i,20)
        ul, uh = p*smin*gl-k, (1-p*dmin)*gh-k
        central = MEIO*(beneficio-k-p*c)
        piso = MEIO*((1-p*(1-smin))*beneficio-k-p*c)
        ok = ul > 0 > uh
        if ok:
            viaveis.append((piso,p))
        if p >= R('.75'):
            print(exibir(p,ul,uh,central,piso),ok)
    pior, p = max(viaveis)
    assert p == R('.9') and pior > 0 and p > max(lim_l,lim_h)
    print('Taxa escolhida e mínimo ganho garantido sob as hipóteses', exibir(p, pior))
    q = MEIO
    ganho = q*(beneficio-k-p*c)
    print('Prob. aprovação, passivo, serviço novo, W, ganho, ganho percentual')
    print(exibir(q, q*l.passivo, q*l.novo, base.W+ganho, ganho, 100*ganho/base.W))
    assert base.W+ganho == R('32.6242015625')
    print('Intervalo aberto para o custo privado de instrução', exibir(
        (1-p*dmin)*gh, p*smin*gl))
    print('Custo máximo por revisão para ganho social positivo, central e adverso')
    print(exibir((beneficio-k)/p, ((1-p*(1-smin))*beneficio-k)/p))
    print('Sensibilidade ao custo de revisão e ao custo fixo por candidato')
    for custo, fixo in [(R('.6'),0),(1,0),(2,0),(3,0),(R('.6'),1)]:
        print(exibir(custo, fixo, q*(beneficio-k-p*custo)-fixo,
                     q*((1-p*(1-smin))*beneficio-k-p*custo)-fixo))
    print('Limiar de bloqueio de imitações revisadas para dissuadir H',exibir((1-k/gh)/p))


    print('Conferência concluída. Linhas inviáveis da grade são cenários hipotéticos.')


if __name__ == '__main__':
    principal()
