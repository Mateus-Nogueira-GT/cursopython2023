"""
Motor de Copywriting
====================
Gera copies formatadas para diferentes plataformas a partir
dos insights extraidos dos artigos.
"""

import random
import logging
from dataclasses import dataclass, field

from .config import AgentConfig, EMOJIS
from .analyzer import InsightConteudo
from .templates.reels import TEMPLATES_REELS
from .templates.carousel import TEMPLATES_CARROSSEL

logger = logging.getLogger(__name__)


@dataclass
class CopyGerada:
    """Representa uma copy gerada pronta para uso."""
    tipo: str  # "reels", "tiktok", "carrossel"
    subtipo: str  # nome do template usado
    conteudo: str
    artigo_fonte: str
    url_fonte: str
    instrucoes: str = ""
    hashtags: list[str] = field(default_factory=list)


class CopywriterEngine:
    """Motor de geracao de copy para multiplas plataformas."""

    def __init__(self, config: AgentConfig = None):
        self.config = config or AgentConfig()

        # CTAs padroes B2B
        self.ctas = [
            "Comenta 'EU QUERO' que eu te mando o guia completo",
            "Salva esse post e manda pro teu socio",
            "Se isso fez sentido, segue pra mais conteudos como esse",
            "Manda esse post pra alguem que precisa ver isso",
            "Comenta AI que eu te explico mais",
            "Quer saber como aplicar isso no seu negocio? Link na bio",
            "Concorda? Comenta aqui embaixo",
            "Qual desses pontos mais te impactou? Comenta!",
            "Segue pra nao perder os proximos insights",
            "Compartilha com quem precisa ouvir isso",
        ]

        # Transicoes para videos
        self.transicoes = [
            "Mas pera, tem mais...",
            "E sabe o que e mais louco?",
            "Agora presta atencao nessa parte...",
            "E a parte mais importante...",
            "Mas aqui e onde fica interessante...",
            "E isso nao e tudo...",
            "O ponto que ninguem fala...",
        ]

        # Hashtags B2B relevantes
        self.hashtags_base = [
            "#inteligenciaartificial", "#ia", "#tecnologia",
            "#negocios", "#empreendedorismo", "#b2b",
            "#marketingdigital", "#inovacao", "#gestao",
            "#crescimento", "#empresas", "#ceo",
            "#transformacaodigital", "#produtividade",
            "#automacao", "#ai", "#futuro",
        ]

    def gerar_todas_copies(self, insight: InsightConteudo) -> list[CopyGerada]:
        """Gera copies para todos os formatos sugeridos de um insight."""
        copies = []

        for tipo in insight.tipo_conteudo_ideal:
            if tipo in ("reels", "tiktok"):
                copy = self.gerar_copy_reels(insight)
                if copy:
                    copies.append(copy)
            elif tipo == "carrossel":
                copy = self.gerar_copy_carrossel(insight)
                if copy:
                    copies.append(copy)

        return copies

    def gerar_copy_reels(self, insight: InsightConteudo) -> CopyGerada:
        """Gera copy para Reels/TikTok."""
        # Escolhe o melhor template baseado no conteudo
        template_nome = self._escolher_template_reels(insight)
        template_info = TEMPLATES_REELS[template_nome]

        # Monta os dados para o template
        dados = self._preparar_dados_reels(insight, template_nome)

        # Preenche o template
        try:
            conteudo = template_info["template"].format(**dados)
        except KeyError as e:
            logger.warning(f"Campo faltando no template reels '{template_nome}': {e}")
            conteudo = self._gerar_reels_fallback(insight)

        # Separa conteudo e instrucoes
        partes = conteudo.split("---")
        copy_texto = partes[0].strip()
        instrucoes = partes[1].strip() if len(partes) > 1 else ""

        return CopyGerada(
            tipo="reels",
            subtipo=template_nome,
            conteudo=copy_texto,
            artigo_fonte=insight.artigo_origem.titulo,
            url_fonte=insight.artigo_origem.url,
            instrucoes=instrucoes,
            hashtags=self._gerar_hashtags(insight),
        )

    def gerar_copy_carrossel(self, insight: InsightConteudo) -> CopyGerada:
        """Gera copy para Carrossel."""
        template_nome = self._escolher_template_carrossel(insight)
        template_info = TEMPLATES_CARROSSEL[template_nome]

        dados = self._preparar_dados_carrossel(insight, template_nome)

        try:
            conteudo = template_info["template"].format(**dados)
        except KeyError as e:
            logger.warning(f"Campo faltando no template carrossel '{template_nome}': {e}")
            conteudo = self._gerar_carrossel_fallback(insight)

        # Separa conteudo e legenda
        partes = conteudo.split("---")
        slides = partes[0].strip()
        legenda_section = partes[1].strip() if len(partes) > 1 else ""

        return CopyGerada(
            tipo="carrossel",
            subtipo=template_nome,
            conteudo=slides,
            artigo_fonte=insight.artigo_origem.titulo,
            url_fonte=insight.artigo_origem.url,
            instrucoes=legenda_section,
            hashtags=self._gerar_hashtags(insight),
        )

    # --- Selecao de templates ---

    def _escolher_template_reels(self, insight: InsightConteudo) -> str:
        """Escolhe o melhor template de Reels baseado no conteudo."""
        if insight.urgencia == "alta":
            return "hook_atencao"
        elif len(insight.pontos_chave) >= 3:
            return "educativo"
        elif insight.dados_estatisticas:
            return "controverso"
        elif "crescimento" in insight.tema_principal:
            return "antes_depois"
        else:
            return "storytelling"

    def _escolher_template_carrossel(self, insight: InsightConteudo) -> str:
        """Escolhe o melhor template de carrossel baseado no conteudo."""
        if len(insight.dados_estatisticas) >= 3:
            return "dados"
        elif len(insight.pontos_chave) >= 3:
            return "educativo"
        else:
            return "educativo"  # Default mais versatil

    # --- Preparacao de dados ---

    def _preparar_dados_reels(self, insight: InsightConteudo, template: str) -> dict:
        """Prepara os dados para preencher template de Reels."""
        pontos = insight.pontos_chave
        cta = random.choice(self.ctas)

        dados_base = {
            "emoji_abertura": EMOJIS["foguete"],
            "gancho_viral": insight.gancho_viral,
            "cta": cta,
            "ponto_chave_1": pontos[0] if len(pontos) > 0 else insight.artigo_origem.resumo[:150],
            "ponto_chave_2": pontos[1] if len(pontos) > 1 else "",
            "ponto_chave_3": pontos[2] if len(pontos) > 2 else "",
            "transicao": random.choice(self.transicoes),
            "angulo_b2b": insight.angulo_b2b,
            "numero_emoji": EMOJIS["seta"],
        }

        # Dados especificos por template
        if template == "storytelling":
            dados_base["contexto_breve"] = insight.artigo_origem.resumo[:200]

        elif template == "controverso":
            dados_base["gancho_controverso"] = f"Todo mundo ERRADO sobre {insight.tema_principal.replace('_', ' ')}"
            dados_base["crenca_comum"] = self._gerar_crenca_comum(insight)
            dados_base["dado_estatistica"] = (
                insight.dados_estatisticas[0] if insight.dados_estatisticas
                else "Os dados mostram uma realidade completamente diferente"
            )

        elif template == "antes_depois":
            dados_base["situacao_antes"] = self._gerar_situacao_antes(insight)
            dados_base["situacao_depois"] = self._gerar_situacao_depois(insight)

        return dados_base

    def _preparar_dados_carrossel(self, insight: InsightConteudo, template: str) -> dict:
        """Prepara os dados para preencher template de carrossel."""
        pontos = insight.pontos_chave
        dados = insight.dados_estatisticas
        cta = random.choice(self.ctas)
        hashtags = " ".join(self._gerar_hashtags(insight))

        titulo_limpo = insight.artigo_origem.titulo
        if len(titulo_limpo) > 60:
            titulo_limpo = titulo_limpo[:57] + "..."

        legenda = (
            f"{EMOJIS['foguete']} {titulo_limpo}\n\n"
            f"{insight.artigo_origem.resumo[:200]}\n\n"
            f"{insight.angulo_b2b}\n\n"
            f"{cta}"
        )

        dados_base = {
            "emoji_capa": EMOJIS["cerebro"],
            "emoji_contexto": EMOJIS["mundo"],
            "emoji_cta": EMOJIS["alvo"],
            "emoji_insight": EMOJIS["lampada"],
            "emoji_dados": EMOJIS["grafico"],
            "numero_emoji": EMOJIS["check"],
            "titulo_capa": titulo_limpo,
            "subtitulo_capa": f"O que empresas B2B precisam saber sobre {insight.tema_principal.replace('_', ' ')}",
            "contexto_detalhado": insight.artigo_origem.resumo[:300],
            "ponto_chave_1": pontos[0] if len(pontos) > 0 else "Ponto em desenvolvimento",
            "ponto_chave_2": pontos[1] if len(pontos) > 1 else "Segundo ponto em desenvolvimento",
            "ponto_chave_3": pontos[2] if len(pontos) > 2 else "Terceiro ponto em desenvolvimento",
            "explicacao_1": self._expandir_ponto(pontos[0]) if pontos else "",
            "explicacao_2": self._expandir_ponto(pontos[1]) if len(pontos) > 1 else "",
            "explicacao_3": self._expandir_ponto(pontos[2]) if len(pontos) > 2 else "",
            "resumo_final": insight.angulo_b2b,
            "cta": cta,
            "legenda_post": legenda,
            "hashtags": hashtags,
            "insight_b2b": insight.angulo_b2b,
            "acao_pratica": f"Avalie como {insight.tema_principal.replace('_', ' ')} pode impactar seu negocio esta semana",
        }

        # Dados especificos para template de dados
        if template == "dados":
            for i in range(3):
                idx = i + 1
                if i < len(dados):
                    dados_base[f"dado_{idx}"] = dados[i]
                    dados_base[f"interpretacao_{idx}"] = f"Isso mostra que {insight.tema_principal.replace('_', ' ')} esta acelerando"
                else:
                    dados_base[f"dado_{idx}"] = pontos[i] if i < len(pontos) else "Dado em analise"
                    dados_base[f"interpretacao_{idx}"] = "O mercado esta mudando rapidamente"

        return dados_base

    # --- Geradores auxiliares ---

    def _gerar_crenca_comum(self, insight: InsightConteudo) -> str:
        """Gera uma crenca comum que sera desafiada."""
        crencas = {
            "ia_automacao": "IA vai substituir todo mundo",
            "crescimento": "crescer significa trabalhar mais horas",
            "produtividade": "produtividade e sobre fazer mais coisas",
            "transformacao_digital": "basta ter um site pra ser digital",
            "tendencias": "so grandes empresas conseguem inovar",
        }
        return crencas.get(insight.tema_principal, "as coisas sempre foram assim")

    def _gerar_situacao_antes(self, insight: InsightConteudo) -> str:
        """Gera descricao da situacao 'antes' para template antes/depois."""
        situacoes = {
            "ia_automacao": "fazendo tudo no manual, gastando horas em tarefas repetitivas",
            "crescimento": "estagnada nos mesmos 70k, sem saber como escalar",
            "produtividade": "time trabalhando 12h/dia e sem resultado",
            "transformacao_digital": "usando planilha pra tudo, perdendo dados",
            "tendencias": "sempre correndo atras do mercado, nunca na frente",
        }
        return situacoes.get(insight.tema_principal, "presa nas mesmas estrategias de 5 anos atras")

    def _gerar_situacao_depois(self, insight: InsightConteudo) -> str:
        """Gera descricao da situacao 'depois' para template antes/depois."""
        situacoes = {
            "ia_automacao": "com IA fazendo o trabalho de 5 pessoas em minutos",
            "crescimento": "escalando 3x o faturamento com a mesma equipe",
            "produtividade": "time produzindo o dobro em metade do tempo",
            "transformacao_digital": "com sistemas integrados gerando dados em tempo real",
            "tendencias": "2 passos a frente da concorrencia, definindo tendencias",
        }
        return situacoes.get(insight.tema_principal, "crescendo de forma previsivel e escalavel")

    def _expandir_ponto(self, ponto: str) -> str:
        """Expande um ponto-chave com contexto adicional."""
        if len(ponto) > 150:
            return ponto[:150] + "..."
        return f"Isso e importante porque impacta diretamente empresas que buscam crescimento sustentavel."

    def _gerar_hashtags(self, insight: InsightConteudo) -> list[str]:
        """Gera hashtags relevantes para o conteudo."""
        hashtags = list(self.hashtags_base[:8])  # Base

        # Adiciona hashtags especificas da categoria
        hashtags_categoria = {
            "ia_automacao": ["#chatgpt", "#automacao", "#aitools"],
            "crescimento": ["#escala", "#faturamento", "#growthhacking"],
            "produtividade": ["#eficiencia", "#timemanagement", "#ferramentas"],
            "transformacao_digital": ["#digital", "#saas", "#cloud"],
            "tendencias": ["#tendencias2026", "#futuro", "#disrupcao"],
        }

        extras = hashtags_categoria.get(insight.tema_principal, [])
        hashtags.extend(extras)

        return hashtags[:15]  # Max 15 hashtags

    def _gerar_reels_fallback(self, insight: InsightConteudo) -> str:
        """Gera copy de Reels quando o template falha."""
        cta = random.choice(self.ctas)
        return f"""
{EMOJIS['foguete']} {insight.gancho_viral}

{insight.pontos_chave[0] if insight.pontos_chave else insight.artigo_origem.resumo[:200]}

{insight.angulo_b2b}

{cta}
---
INSTRUCOES DE VIDEO:
- Duracao: 15-30 segundos
- Hook forte no inicio
- Texto na tela
- CTA no final
"""

    def _gerar_carrossel_fallback(self, insight: InsightConteudo) -> str:
        """Gera copy de carrossel quando o template falha."""
        cta = random.choice(self.ctas)
        slides = f"""
=== SLIDE 1 (CAPA) ===
{EMOJIS['cerebro']} {insight.artigo_origem.titulo}

=== SLIDE 2 ===
{insight.artigo_origem.resumo[:300]}

"""
        for i, ponto in enumerate(insight.pontos_chave[:3], start=3):
            slides += f"""=== SLIDE {i} ===
{EMOJIS['check']} {ponto}

"""
        slides += f"""=== SLIDE FINAL ===
{cta}
---
LEGENDA: {insight.artigo_origem.resumo[:200]}

HASHTAGS: {' '.join(self._gerar_hashtags(insight))}
"""
        return slides
