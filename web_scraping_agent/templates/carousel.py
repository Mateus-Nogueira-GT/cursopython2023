"""
Templates de Copy para Carrossel (Instagram/LinkedIn)
=====================================================
Formatos educativos, com multiplos slides e valor entregue.
"""


# ========================================
# CARROSSEL - FORMATOS DE COPY
# ========================================

CARROSSEL_EDUCATIVO = """
=== SLIDE 1 (CAPA) ===
{emoji_capa} {titulo_capa}

{subtitulo_capa}

[Salva esse post]

=== SLIDE 2 (CONTEXTO) ===
{emoji_contexto} O que esta acontecendo?

{contexto_detalhado}

=== SLIDE 3 ===
{numero_emoji} {ponto_chave_1}

{explicacao_1}

=== SLIDE 4 ===
{numero_emoji} {ponto_chave_2}

{explicacao_2}

=== SLIDE 5 ===
{numero_emoji} {ponto_chave_3}

{explicacao_3}

=== SLIDE 6 (CTA) ===
{emoji_cta} Resumindo:

{resumo_final}

{cta}

---
LEGENDA DO POST:
{legenda_post}

HASHTAGS:
{hashtags}
"""

CARROSSEL_DADOS = """
=== SLIDE 1 (CAPA) ===
{emoji_capa} {titulo_capa}

Os numeros nao mentem {emoji_dados}

=== SLIDE 2 ===
DADO #1
{dado_1}

O que isso significa: {interpretacao_1}

=== SLIDE 3 ===
DADO #2
{dado_2}

O que isso significa: {interpretacao_2}

=== SLIDE 4 ===
DADO #3
{dado_3}

O que isso significa: {interpretacao_3}

=== SLIDE 5 (INSIGHT) ===
{emoji_insight} O que isso muda no seu negocio?

{insight_b2b}

=== SLIDE 6 (CTA) ===
{emoji_cta} Acao pratica:

{acao_pratica}

{cta}

---
LEGENDA DO POST:
{legenda_post}

HASHTAGS:
{hashtags}
"""

CARROSSEL_PASSO_A_PASSO = """
=== SLIDE 1 (CAPA) ===
{emoji_capa} {titulo_capa}

Passo a passo para {objetivo}

=== SLIDE 2 (PROBLEMA) ===
{emoji_problema} O problema:

{descricao_problema}

=== SLIDE 3 ===
PASSO 1: {passo_1_titulo}

{passo_1_descricao}

=== SLIDE 4 ===
PASSO 2: {passo_2_titulo}

{passo_2_descricao}

=== SLIDE 5 ===
PASSO 3: {passo_3_titulo}

{passo_3_descricao}

=== SLIDE 6 (RESULTADO) ===
{emoji_resultado} Resultado:

{resultado_esperado}

=== SLIDE 7 (CTA) ===
{cta}

---
LEGENDA DO POST:
{legenda_post}

HASHTAGS:
{hashtags}
"""

CARROSSEL_MITOS = """
=== SLIDE 1 (CAPA) ===
{emoji_capa} {numero_mitos} MITOS sobre {tema}

que estao TRAVANDO seu negocio

=== SLIDE 2 ===
MITO #{numero_1}: "{mito_1}"

{emoji_verdade} VERDADE: {verdade_1}

=== SLIDE 3 ===
MITO #{numero_2}: "{mito_2}"

{emoji_verdade} VERDADE: {verdade_2}

=== SLIDE 4 ===
MITO #{numero_3}: "{mito_3}"

{emoji_verdade} VERDADE: {verdade_3}

=== SLIDE 5 (CONCLUSAO) ===
{emoji_conclusao} A real e que:

{conclusao}

=== SLIDE 6 (CTA) ===
{cta}

---
LEGENDA DO POST:
{legenda_post}

HASHTAGS:
{hashtags}
"""

CARROSSEL_COMPARATIVO = """
=== SLIDE 1 (CAPA) ===
{emoji_capa} {titulo_capa}

{opcao_a} vs {opcao_b}

=== SLIDE 2 (OPCAO A) ===
{emoji_a} {opcao_a}

{descricao_a}

Pros: {pros_a}
Contras: {contras_a}

=== SLIDE 3 (OPCAO B) ===
{emoji_b} {opcao_b}

{descricao_b}

Pros: {pros_b}
Contras: {contras_b}

=== SLIDE 4 (VEREDICTO) ===
{emoji_veredicto} Veredicto:

{veredicto}

Para empresas que faturam 70k+: {recomendacao_b2b}

=== SLIDE 5 (CTA) ===
{cta}

---
LEGENDA DO POST:
{legenda_post}

HASHTAGS:
{hashtags}
"""


# Lista de todos os templates disponiveis
TEMPLATES_CARROSSEL = {
    "educativo": {
        "template": CARROSSEL_EDUCATIVO,
        "descricao": "Carrossel educativo com 3 pontos-chave - versatil",
        "slides": 6,
    },
    "dados": {
        "template": CARROSSEL_DADOS,
        "descricao": "Carrossel baseado em dados/estatisticas - alta credibilidade",
        "slides": 6,
    },
    "passo_a_passo": {
        "template": CARROSSEL_PASSO_A_PASSO,
        "descricao": "Tutorial passo a passo - alto valor percebido",
        "slides": 7,
    },
    "mitos": {
        "template": CARROSSEL_MITOS,
        "descricao": "Derrubando mitos - alto engajamento",
        "slides": 6,
    },
    "comparativo": {
        "template": CARROSSEL_COMPARATIVO,
        "descricao": "Comparacao entre opcoes - ajuda na decisao",
        "slides": 5,
    },
}
