"""
Modulo de Analise de Conteudo
=============================
Analisa artigos extraidos e identifica tendencias, insights e
pontos-chave para geracao de copy.
"""

import re
import logging
from dataclasses import dataclass, field

from .scraper import Artigo
from .config import AgentConfig

logger = logging.getLogger(__name__)


@dataclass
class InsightConteudo:
    """Insight extraido de um artigo para geracao de copy."""
    artigo_origem: Artigo
    tema_principal: str
    pontos_chave: list[str]
    gancho_viral: str
    angulo_b2b: str
    dados_estatisticas: list[str]
    urgencia: str  # "alta", "media", "baixa"
    tipo_conteudo_ideal: list[str]  # ["reels", "tiktok", "carrossel"]


@dataclass
class TendenciaIdentificada:
    """Tendencia identificada a partir de multiplos artigos."""
    tema: str
    artigos_relacionados: list[Artigo]
    frequencia: int
    relevancia_media: float
    resumo_tendencia: str


class AnalisadorConteudo:
    """Analisa artigos e extrai insights acionaveis para copywriting."""

    def __init__(self, config: AgentConfig = None):
        self.config = config or AgentConfig()

        # Categorias de conteudo B2B
        self.categorias = {
            "ia_automacao": {
                "palavras": ["inteligencia artificial", "ai", "ia", "machine learning",
                             "automacao", "automation", "chatgpt", "gpt", "claude",
                             "llm", "agentes", "agents", "copilot"],
                "angulo_b2b": "Como IA pode aumentar eficiencia e reduzir custos operacionais"
            },
            "crescimento": {
                "palavras": ["crescimento", "growth", "scale", "escalar", "receita",
                             "revenue", "faturamento", "roi", "lucro", "profit"],
                "angulo_b2b": "Estrategias comprovadas para escalar o faturamento"
            },
            "produtividade": {
                "palavras": ["produtividade", "productivity", "eficiencia", "efficiency",
                             "otimizacao", "optimization", "tempo", "time"],
                "angulo_b2b": "Ferramentas e metodos para fazer mais com menos"
            },
            "transformacao_digital": {
                "palavras": ["transformacao digital", "digital transformation", "saas",
                             "cloud", "nuvem", "software", "plataforma", "platform"],
                "angulo_b2b": "Modernizacao tecnologica como vantagem competitiva"
            },
            "tendencias": {
                "palavras": ["tendencia", "trend", "futuro", "future", "inovacao",
                             "innovation", "disrupcao", "disruption", "2025", "2026"],
                "angulo_b2b": "Tendencias que vao definir o mercado nos proximos meses"
            },
        }

        # Templates de ganchos virais por categoria
        self.ganchos_por_categoria = {
            "ia_automacao": [
                "A IA acabou de mudar TUDO para empresas que faturam 70k+",
                "Enquanto voce le isso, sua concorrencia ja esta usando IA para...",
                "3 formas que a IA pode DOBRAR sua produtividade essa semana",
                "Se voce nao esta usando IA no seu negocio, esta perdendo dinheiro",
                "O que o CEO da {empresa} descobriu sobre IA vai te chocar",
            ],
            "crescimento": [
                "A estrategia que fez empresas crescerem 3x em 6 meses",
                "Voce esta cometendo esse erro que TRAVA o crescimento",
                "O segredo que empresas de 70k+ usam para escalar",
                "Para de fazer isso se quer faturar mais",
                "1 mudanca que separou empresas que crescem das que estagnam",
            ],
            "produtividade": [
                "Voce esta trabalhando 12h por dia e nao precisa",
                "A rotina que fez esse CEO recuperar 20h por semana",
                "3 ferramentas que eliminam 80% do trabalho repetitivo",
                "Se seu time ainda faz isso manualmente, voce esta ATRASADO",
                "O metodo que transforma 8h de trabalho em 2h",
            ],
            "transformacao_digital": [
                "Sua empresa ainda usa planilha? Precisamos conversar...",
                "O custo REAL de nao se digitalizar em 2025",
                "Empresas que ignoraram isso perderam 40% do mercado",
                "A transformacao que custou R$0 e gerou milhoes",
                "3 sinais de que sua empresa precisa se modernizar AGORA",
            ],
            "tendencias": [
                "ATENCAO: Isso vai mudar seu mercado nos proximos 90 dias",
                "A tendencia que ninguem esta falando (mas deveria)",
                "Se prepare: 2026 vai ser o ano de quem fizer ISSO",
                "Os 5 movimentos que vao definir quem sobrevive no mercado",
                "O futuro dos negocios ja chegou. Voce esta pronto?",
            ],
        }

    def analisar_artigo(self, artigo: Artigo) -> InsightConteudo:
        """Analisa um artigo e extrai insights para copy."""
        categoria = self._identificar_categoria(artigo)
        pontos_chave = self._extrair_pontos_chave(artigo)
        gancho = self._gerar_gancho_viral(artigo, categoria)
        angulo = self._definir_angulo_b2b(artigo, categoria)
        dados = self._extrair_dados_estatisticas(artigo)
        urgencia = self._avaliar_urgencia(artigo)
        tipos = self._sugerir_tipos_conteudo(artigo, pontos_chave, dados)

        return InsightConteudo(
            artigo_origem=artigo,
            tema_principal=categoria,
            pontos_chave=pontos_chave,
            gancho_viral=gancho,
            angulo_b2b=angulo,
            dados_estatisticas=dados,
            urgencia=urgencia,
            tipo_conteudo_ideal=tipos,
        )

    def analisar_multiplos(self, artigos: list[Artigo]) -> list[InsightConteudo]:
        """Analisa multiplos artigos e retorna insights ordenados por relevancia."""
        insights = []
        for artigo in artigos:
            try:
                insight = self.analisar_artigo(artigo)
                insights.append(insight)
            except Exception as e:
                logger.warning(f"Erro ao analisar '{artigo.titulo}': {e}")

        return insights

    def identificar_tendencias(self, artigos: list[Artigo]) -> list[TendenciaIdentificada]:
        """Identifica tendencias a partir de multiplos artigos."""
        # Agrupa artigos por categoria
        por_categoria: dict[str, list[Artigo]] = {}
        for artigo in artigos:
            cat = self._identificar_categoria(artigo)
            por_categoria.setdefault(cat, []).append(artigo)

        tendencias = []
        for tema, arts in por_categoria.items():
            if len(arts) >= 2:  # So considera tendencia com 2+ artigos
                relevancia_media = sum(a.relevancia_score for a in arts) / len(arts)
                resumo = self._resumir_tendencia(tema, arts)
                tendencias.append(TendenciaIdentificada(
                    tema=tema,
                    artigos_relacionados=arts,
                    frequencia=len(arts),
                    relevancia_media=relevancia_media,
                    resumo_tendencia=resumo,
                ))

        tendencias.sort(key=lambda t: t.relevancia_media * t.frequencia, reverse=True)
        return tendencias

    # --- Metodos auxiliares ---

    def _identificar_categoria(self, artigo: Artigo) -> str:
        """Identifica a categoria principal do artigo."""
        texto = f"{artigo.titulo} {artigo.resumo}".lower()
        scores = {}

        for cat, info in self.categorias.items():
            score = sum(1 for p in info["palavras"] if p.lower() in texto)
            scores[cat] = score

        if not scores or max(scores.values()) == 0:
            return "tendencias"  # Default

        return max(scores, key=scores.get)

    def _extrair_pontos_chave(self, artigo: Artigo) -> list[str]:
        """Extrai os pontos-chave do artigo."""
        texto = artigo.conteudo_completo
        sentencas = re.split(r'[.!?]+', texto)

        pontos = []
        palavras_importantes = set()
        for cat_info in self.categorias.values():
            palavras_importantes.update(p.lower() for p in cat_info["palavras"])

        for sentenca in sentencas:
            sentenca = sentenca.strip()
            if len(sentenca) < 20 or len(sentenca) > 300:
                continue

            # Prioriza sentencas com palavras-chave
            sentenca_lower = sentenca.lower()
            relevante = any(p in sentenca_lower for p in palavras_importantes)

            # Prioriza sentencas com numeros/dados
            tem_dados = bool(re.search(r'\d+%|\$\d+|R\$\s?\d+|\d+x|\d+ (milhoes|bilhoes|mil)', sentenca))

            if relevante or tem_dados:
                pontos.append(sentenca)

        # Retorna os 5 pontos mais relevantes
        return pontos[:5] if pontos else [artigo.resumo[:200]]

    def _gerar_gancho_viral(self, artigo: Artigo, categoria: str) -> str:
        """Gera um gancho viral baseado no conteudo do artigo."""
        ganchos = self.ganchos_por_categoria.get(categoria, self.ganchos_por_categoria["tendencias"])

        # Escolhe o gancho mais adequado baseado no conteudo
        titulo_lower = artigo.titulo.lower()

        # Se tem numeros/dados, usa gancho com dados
        if re.search(r'\d+%|\d+x', artigo.titulo):
            for g in ganchos:
                if any(w in g.lower() for w in ["estrategia", "metodo", "segredo"]):
                    return g

        # Se menciona uma empresa especifica
        if re.search(r'(google|microsoft|apple|meta|openai|amazon|nvidia)', titulo_lower):
            for g in ganchos:
                if "{empresa}" in g:
                    empresa = re.search(
                        r'(Google|Microsoft|Apple|Meta|OpenAI|Amazon|Nvidia)',
                        artigo.titulo, re.I
                    )
                    if empresa:
                        return g.replace("{empresa}", empresa.group())

        # Se e urgente/breaking
        if any(w in titulo_lower for w in ["breaking", "urgente", "novo", "lancou", "acaba de"]):
            for g in ganchos:
                if any(w in g.lower() for w in ["atencao", "acabou", "agora"]):
                    return g

        return ganchos[0]  # Default: primeiro gancho da categoria

    def _definir_angulo_b2b(self, artigo: Artigo, categoria: str) -> str:
        """Define o angulo B2B para o conteudo."""
        cat_info = self.categorias.get(categoria, {})
        angulo_base = cat_info.get("angulo_b2b", "Insights tecnologicos para empresas B2B")

        # Personaliza baseado no conteudo
        texto_lower = f"{artigo.titulo} {artigo.resumo}".lower()

        if any(w in texto_lower for w in ["custo", "preco", "investimento", "roi"]):
            return f"{angulo_base} - Foco em ROI e reducao de custos"
        elif any(w in texto_lower for w in ["competicao", "mercado", "concorrencia"]):
            return f"{angulo_base} - Foco em vantagem competitiva"
        elif any(w in texto_lower for w in ["equipe", "time", "rh", "talento"]):
            return f"{angulo_base} - Foco em gestao de pessoas e talentos"

        return angulo_base

    def _extrair_dados_estatisticas(self, artigo: Artigo) -> list[str]:
        """Extrai dados numericos e estatisticas do artigo."""
        texto = artigo.conteudo_completo
        dados = []

        # Padroes de dados
        padroes = [
            r'\d+%\s+[^.]+',                           # Percentuais
            r'\$[\d,.]+\s*(bilhoes|milhoes|mil|billion|million)',  # Valores em dolar
            r'R\$\s*[\d,.]+\s*(bilhoes|milhoes|mil)?',  # Valores em real
            r'\d+x\s+[^.]+',                            # Multiplicadores
            r'\d+\s*(bilhoes|milhoes|mil)\s+[^.]+',     # Numeros grandes
        ]

        for padrao in padroes:
            matches = re.findall(padrao, texto, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    match = " ".join(match)
                dado = match.strip()
                if len(dado) > 10 and dado not in dados:
                    dados.append(dado)

        return dados[:5]

    def _avaliar_urgencia(self, artigo: Artigo) -> str:
        """Avalia a urgencia/timing do conteudo."""
        texto_lower = f"{artigo.titulo} {artigo.resumo}".lower()

        palavras_alta = ["breaking", "urgente", "agora", "hoje", "acaba de",
                         "lancou", "just", "now", "breaking", "exclusive"]
        palavras_media = ["novo", "new", "update", "atualizacao", "recente",
                          "recently", "esta semana", "this week"]

        if any(w in texto_lower for w in palavras_alta):
            return "alta"
        elif any(w in texto_lower for w in palavras_media):
            return "media"
        return "baixa"

    def _sugerir_tipos_conteudo(self, artigo: Artigo, pontos: list[str],
                                 dados: list[str]) -> list[str]:
        """Sugere os melhores tipos de conteudo para esse artigo."""
        tipos = []

        # Reels/TikTok: bom para ganchos virais e noticias rapidas
        if len(artigo.resumo) < 500:
            tipos.append("reels")
            tipos.append("tiktok")

        # Carrossel: bom para conteudo educativo com multiplos pontos
        if len(pontos) >= 3:
            tipos.append("carrossel")

        # Se tem dados, carrossel e otimo
        if len(dados) >= 2 and "carrossel" not in tipos:
            tipos.append("carrossel")

        # Se nao sugeriu nada, sugere todos
        if not tipos:
            tipos = ["reels", "tiktok", "carrossel"]

        return tipos

    def _resumir_tendencia(self, tema: str, artigos: list[Artigo]) -> str:
        """Cria um resumo de tendencia a partir de multiplos artigos."""
        titulos = [a.titulo for a in artigos[:5]]
        nome_tema = tema.replace("_", " ").title()
        return (
            f"Tendencia em {nome_tema}: {len(artigos)} artigos encontrados. "
            f"Destaques: {'; '.join(titulos[:3])}"
        )
