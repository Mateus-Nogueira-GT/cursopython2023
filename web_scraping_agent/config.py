"""
Configuracoes do Agente de Web Scraping e Copywriting
"""

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AgentConfig:
    """Configuracao principal do agente."""

    # Nicho e publico
    nicho: str = "Tecnologia, IA e Crescimento Empresarial"
    publico_alvo: str = "Empresas B2B que faturam 70k+/mes"
    tom_de_voz: str = "Profissional, autoritativo, direto e com insights acionaveis"
    idioma: str = "pt-BR"

    # Sites padrao para monitorar
    sites_padrao: list = field(default_factory=lambda: [
        "https://techcrunch.com",
        "https://www.theverge.com",
        "https://arstechnica.com",
        "https://www.wired.com",
        "https://olhardigital.com.br",
        "https://tecnoblog.net",
        "https://exame.com/tecnologia",
        "https://www.bloomberg.com/technology",
    ])

    # Palavras-chave para filtrar conteudo relevante
    palavras_chave: list = field(default_factory=lambda: [
        "inteligencia artificial", "artificial intelligence", "AI",
        "machine learning", "automacao", "automation",
        "ChatGPT", "GPT", "Claude", "LLM",
        "startup", "crescimento", "growth", "scale",
        "produtividade", "productivity", "eficiencia",
        "transformacao digital", "digital transformation",
        "SaaS", "B2B", "enterprise",
        "receita", "revenue", "faturamento",
        "inovacao", "innovation", "tecnologia",
        "agentes", "agents", "copilot",
    ])

    # Configuracoes de scraping
    request_timeout: int = 15
    max_artigos_por_site: int = 5
    user_agent: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )

    # Diretorio de saida
    output_dir: str = "output"

    # API Key para IA (opcional - para geracao avancada)
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    def __post_init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")


# Emojis para formatacao de copy
EMOJIS = {
    "foguete": "\U0001f680",
    "cerebro": "\U0001f9e0",
    "grafico": "\U0001f4c8",
    "alvo": "\U0001f3af",
    "lampada": "\U0001f4a1",
    "fogo": "\U0001f525",
    "estrela": "\u2b50",
    "check": "\u2705",
    "seta": "\u27a1\ufe0f",
    "pare": "\U0001f6d1",
    "coroa": "\U0001f451",
    "diamante": "\U0001f48e",
    "dinheiro": "\U0001f4b0",
    "robo": "\U0001f916",
    "mundo": "\U0001f30d",
    "relogio": "\u23f0",
    "ponto": "\U0001f534",
    "warning": "\u26a0\ufe0f",
    "megafone": "\U0001f4e3",
    "olho": "\U0001f441\ufe0f",
}
