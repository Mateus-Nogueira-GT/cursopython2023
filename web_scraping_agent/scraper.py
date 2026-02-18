"""
Modulo de Web Scraping
======================
Responsavel por acessar sites, extrair artigos e conteudos relevantes.
"""

import re
import time
import logging
from dataclasses import dataclass, field
from typing import Optional
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

from .config import AgentConfig

logger = logging.getLogger(__name__)


@dataclass
class Artigo:
    """Representa um artigo extraido de um site."""
    titulo: str
    url: str
    resumo: str
    conteudo_completo: str
    site_origem: str
    data_publicacao: Optional[str] = None
    autor: Optional[str] = None
    tags: list = field(default_factory=list)
    relevancia_score: float = 0.0

    def __str__(self):
        return f"[{self.site_origem}] {self.titulo}"


class WebScraper:
    """Scraper principal para extrair conteudo de sites."""

    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": self.config.user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
        })

    def buscar_pagina(self, url: str) -> Optional[BeautifulSoup]:
        """Faz request para uma URL e retorna o BeautifulSoup."""
        try:
            response = self.session.get(
                url,
                timeout=self.config.request_timeout,
                allow_redirects=True,
            )
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.RequestException as e:
            logger.warning(f"Erro ao acessar {url}: {e}")
            return None

    def extrair_links_artigos(self, url: str) -> list[str]:
        """Extrai links de artigos de uma pagina principal."""
        soup = self.buscar_pagina(url)
        if not soup:
            return []

        links = []
        base_domain = urlparse(url).netloc

        # Busca links em tags comuns de artigos
        selectores = [
            "article a[href]",
            "h2 a[href]",
            "h3 a[href]",
            ".post-title a[href]",
            ".entry-title a[href]",
            ".article-title a[href]",
            ".story-title a[href]",
            "[class*='card'] a[href]",
            "[class*='headline'] a[href]",
            "[class*='title'] a[href]",
        ]

        urls_encontradas = set()
        for seletor in selectores:
            for tag in soup.select(seletor):
                href = tag.get("href", "")
                if not href or href.startswith("#") or href.startswith("javascript:"):
                    continue

                # Converte para URL absoluta
                full_url = urljoin(url, href)

                # Filtra apenas links do mesmo dominio
                if urlparse(full_url).netloc == base_domain or not urlparse(href).netloc:
                    full_url = urljoin(url, href)

                # Evita duplicatas e links irrelevantes
                if full_url not in urls_encontradas and self._eh_link_artigo(full_url):
                    urls_encontradas.add(full_url)
                    links.append(full_url)

        return links[:self.config.max_artigos_por_site]

    def extrair_artigo(self, url: str) -> Optional[Artigo]:
        """Extrai o conteudo completo de um artigo."""
        soup = self.buscar_pagina(url)
        if not soup:
            return None

        titulo = self._extrair_titulo(soup)
        if not titulo:
            return None

        conteudo = self._extrair_conteudo(soup)
        if not conteudo or len(conteudo) < 100:
            return None

        resumo = self._gerar_resumo(conteudo)
        autor = self._extrair_autor(soup)
        data = self._extrair_data(soup)
        tags = self._extrair_tags(soup)
        site_origem = urlparse(url).netloc

        artigo = Artigo(
            titulo=titulo,
            url=url,
            resumo=resumo,
            conteudo_completo=conteudo,
            site_origem=site_origem,
            data_publicacao=data,
            autor=autor,
            tags=tags,
        )

        # Calcula relevancia baseada nas palavras-chave
        artigo.relevancia_score = self._calcular_relevancia(artigo)

        return artigo

    def scrape_site(self, url: str) -> list[Artigo]:
        """Faz scraping completo de um site: lista artigos e extrai conteudo."""
        logger.info(f"Iniciando scraping de {url}...")
        artigos = []

        links = self.extrair_links_artigos(url)
        logger.info(f"  Encontrados {len(links)} links de artigos")

        for i, link in enumerate(links):
            logger.info(f"  Extraindo artigo {i+1}/{len(links)}: {link}")
            artigo = self.extrair_artigo(link)
            if artigo and artigo.relevancia_score > 0:
                artigos.append(artigo)
                logger.info(f"    -> {artigo.titulo} (score: {artigo.relevancia_score:.2f})")
            time.sleep(1)  # Respeita rate limiting

        # Ordena por relevancia
        artigos.sort(key=lambda a: a.relevancia_score, reverse=True)
        logger.info(f"  Total de artigos relevantes: {len(artigos)}")

        return artigos

    def scrape_multiplos_sites(self, urls: Optional[list[str]] = None) -> list[Artigo]:
        """Faz scraping de multiplos sites e retorna artigos ordenados por relevancia."""
        urls = urls or self.config.sites_padrao
        todos_artigos = []

        for url in urls:
            try:
                artigos = self.scrape_site(url)
                todos_artigos.extend(artigos)
            except Exception as e:
                logger.error(f"Erro ao processar {url}: {e}")

        # Ordena todos por relevancia
        todos_artigos.sort(key=lambda a: a.relevancia_score, reverse=True)
        return todos_artigos

    def scrape_url_direta(self, url: str) -> Optional[Artigo]:
        """Scraping direto de uma URL especifica (artigo unico)."""
        return self.extrair_artigo(url)

    # --- Metodos auxiliares ---

    def _extrair_titulo(self, soup: BeautifulSoup) -> Optional[str]:
        """Extrai o titulo do artigo."""
        # Tenta og:title primeiro (mais confiavel)
        og_title = soup.find("meta", property="og:title")
        if og_title and og_title.get("content"):
            return og_title["content"].strip()

        # Tenta h1
        h1 = soup.find("h1")
        if h1:
            return h1.get_text(strip=True)

        # Tenta title tag
        title = soup.find("title")
        if title:
            return title.get_text(strip=True)

        return None

    def _extrair_conteudo(self, soup: BeautifulSoup) -> str:
        """Extrai o conteudo principal do artigo."""
        # Remove elementos desnecessarios
        for tag in soup.find_all(["script", "style", "nav", "header",
                                   "footer", "aside", "iframe", "form"]):
            tag.decompose()

        # Tenta encontrar o conteudo principal
        selectores_conteudo = [
            "article",
            "[class*='article-body']",
            "[class*='post-content']",
            "[class*='entry-content']",
            "[class*='story-body']",
            "[class*='content-body']",
            "[class*='article-content']",
            "main",
            "[role='main']",
        ]

        for seletor in selectores_conteudo:
            conteudo = soup.select_one(seletor)
            if conteudo:
                paragrafos = conteudo.find_all("p")
                if paragrafos:
                    texto = "\n\n".join(p.get_text(strip=True) for p in paragrafos)
                    if len(texto) > 100:
                        return texto

        # Fallback: pega todos os paragrafos
        paragrafos = soup.find_all("p")
        texto = "\n\n".join(p.get_text(strip=True) for p in paragrafos if len(p.get_text(strip=True)) > 30)
        return texto

    def _extrair_autor(self, soup: BeautifulSoup) -> Optional[str]:
        """Extrai o autor do artigo."""
        # Meta tag
        autor_meta = soup.find("meta", {"name": "author"})
        if autor_meta and autor_meta.get("content"):
            return autor_meta["content"].strip()

        # Schema.org
        autor_tag = soup.find(["span", "a", "div"], class_=re.compile(r"author", re.I))
        if autor_tag:
            return autor_tag.get_text(strip=True)

        return None

    def _extrair_data(self, soup: BeautifulSoup) -> Optional[str]:
        """Extrai a data de publicacao."""
        # Meta tags
        for meta_name in ["article:published_time", "datePublished", "date"]:
            meta = soup.find("meta", property=meta_name) or soup.find("meta", {"name": meta_name})
            if meta and meta.get("content"):
                return meta["content"][:10]  # Apenas a data YYYY-MM-DD

        # Tag time
        time_tag = soup.find("time")
        if time_tag:
            return time_tag.get("datetime", time_tag.get_text(strip=True))[:10]

        return None

    def _extrair_tags(self, soup: BeautifulSoup) -> list[str]:
        """Extrai tags/categorias do artigo."""
        tags = []
        meta_keywords = soup.find("meta", {"name": "keywords"})
        if meta_keywords and meta_keywords.get("content"):
            tags = [t.strip() for t in meta_keywords["content"].split(",")]
        return tags[:10]

    def _gerar_resumo(self, conteudo: str, max_chars: int = 300) -> str:
        """Gera um resumo do conteudo."""
        if len(conteudo) <= max_chars:
            return conteudo
        # Corta na ultima frase completa antes do limite
        resumo = conteudo[:max_chars]
        ultimo_ponto = resumo.rfind(".")
        if ultimo_ponto > 100:
            return resumo[:ultimo_ponto + 1]
        return resumo + "..."

    def _calcular_relevancia(self, artigo: Artigo) -> float:
        """Calcula score de relevancia baseado nas palavras-chave configuradas."""
        texto = f"{artigo.titulo} {artigo.resumo} {artigo.conteudo_completo}".lower()
        score = 0.0

        for palavra in self.config.palavras_chave:
            contagem = texto.count(palavra.lower())
            if contagem > 0:
                # Peso maior para palavras no titulo
                if palavra.lower() in artigo.titulo.lower():
                    score += 3.0
                score += min(contagem * 0.5, 5.0)  # Cap de 5 pontos por palavra

        # Normaliza pelo tamanho do conteudo (favorece conteudo substancial)
        if len(artigo.conteudo_completo) > 500:
            score *= 1.2

        return round(score, 2)

    def _eh_link_artigo(self, url: str) -> bool:
        """Verifica se um link parece ser de um artigo (nao categoria/tag/etc)."""
        path = urlparse(url).path.lower()

        # Ignora links irrelevantes
        padroes_ignorar = [
            "/tag/", "/category/", "/author/", "/page/",
            "/search", "/login", "/register", "/about",
            "/contact", "/privacy", "/terms", "/feed",
            ".jpg", ".png", ".gif", ".pdf", ".css", ".js",
            "/wp-admin", "/wp-content",
        ]

        for padrao in padroes_ignorar:
            if padrao in path:
                return False

        # Deve ter pelo menos algum path (nao apenas dominio)
        return len(path) > 5
