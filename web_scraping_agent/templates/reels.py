"""
Templates de Copy para Reels e TikTok
======================================
Formatos curtos, virais, com hooks fortes para video curto.
"""


# ========================================
# REELS / TIKTOK - FORMATOS DE COPY
# ========================================

HOOK_ATENCAO = """
{emoji_abertura} {gancho_viral}

{ponto_chave_1}

{transicao}

{ponto_chave_2}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 15-30 segundos
- Comece com o hook olhando para camera
- Use texto na tela com os pontos-chave
- Finalize com CTA forte
"""

STORYTELLING_CURTO = """
{emoji_abertura} {gancho_viral}

Contexto: {contexto_breve}

O que aconteceu: {ponto_chave_1}

Por que isso importa pra voce: {angulo_b2b}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 30-60 segundos
- Comece com o hook + pausa dramatica
- Conte a historia com cortes rapidos
- Finalize mostrando o impacto no negocio
"""

EDUCATIVO_RAPIDO = """
{emoji_abertura} {gancho_viral}

{numero_emoji} {ponto_chave_1}

{numero_emoji} {ponto_chave_2}

{numero_emoji} {ponto_chave_3}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 30-45 segundos
- Use transicoes entre cada ponto
- Texto na tela com cada numero/ponto
- Ritmo rapido, energia alta
"""

CONTROVERSO = """
{emoji_abertura} {gancho_controverso}

Todo mundo fala que {crenca_comum}...

Mas a verdade e que {ponto_chave_1}

{dado_estatistica}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 20-40 segundos
- Comece confrontando a camera
- Use tom desafiador mas profissional
- Finalize com prova/dado
"""

ANTES_DEPOIS = """
{emoji_abertura} POV: Sua empresa {situacao_antes}

vs

POV: Sua empresa {situacao_depois}

A diferenca? {ponto_chave_1}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 15-30 segundos
- Split screen ou transicao dramatica
- Antes: tom cinza/lento
- Depois: cores vibrantes/energia
"""


# Lista de todos os templates disponiveis
TEMPLATES_REELS = {
    "hook_atencao": {
        "template": HOOK_ATENCAO,
        "descricao": "Hook direto com chamada de atencao - ideal para noticias",
        "campos": ["emoji_abertura", "gancho_viral", "ponto_chave_1",
                    "transicao", "ponto_chave_2", "cta"],
    },
    "storytelling": {
        "template": STORYTELLING_CURTO,
        "descricao": "Narrativa curta com contexto - ideal para cases",
        "campos": ["emoji_abertura", "gancho_viral", "contexto_breve",
                    "ponto_chave_1", "angulo_b2b", "cta"],
    },
    "educativo": {
        "template": EDUCATIVO_RAPIDO,
        "descricao": "Lista educativa rapida - ideal para dicas e insights",
        "campos": ["emoji_abertura", "gancho_viral", "numero_emoji",
                    "ponto_chave_1", "ponto_chave_2", "ponto_chave_3", "cta"],
    },
    "controverso": {
        "template": CONTROVERSO,
        "descricao": "Desafia crenca comum - alto engajamento",
        "campos": ["emoji_abertura", "gancho_controverso", "crenca_comum",
                    "ponto_chave_1", "dado_estatistica", "cta"],
    },
    "antes_depois": {
        "template": ANTES_DEPOIS,
        "descricao": "Transformacao antes/depois - ideal para solucoes",
        "campos": ["emoji_abertura", "situacao_antes", "situacao_depois",
                    "ponto_chave_1", "cta"],
    },
}
