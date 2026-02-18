#!/usr/bin/env python3
"""
Web Scraping Agent - CLI Principal
===================================
Agente de pesquisa web e geracao de copy para conteudo B2B.

Uso:
    python -m web_scraping_agent                    # Scraping dos sites padrao
    python -m web_scraping_agent --urls URL1 URL2   # Scraping de URLs especificas
    python -m web_scraping_agent --busca "IA 2026"  # Busca por palavras-chave
    python -m web_scraping_agent --artigo URL        # Analisa um artigo especifico
"""

import argparse
import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

from .config import AgentConfig, EMOJIS
from .scraper import WebScraper, Artigo
from .analyzer import AnalisadorConteudo, InsightConteudo
from .copywriter import CopywriterEngine, CopyGerada


# Configuracao de logging
def setup_logging(verbose: bool = False):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )


def print_header():
    """Imprime o cabecalho do agente."""
    print("\n" + "=" * 60)
    print(f"  {EMOJIS['robo']} WEB SCRAPING AGENT - Copy B2B")
    print(f"  {EMOJIS['alvo']} Nicho: Tecnologia, IA e Crescimento Empresarial")
    print(f"  {EMOJIS['diamante']} Publico: Empresas B2B (70k+/mes)")
    print("=" * 60 + "\n")


def print_artigo_resumo(artigo: Artigo, indice: int):
    """Imprime resumo de um artigo encontrado."""
    print(f"\n{EMOJIS['seta']} [{indice}] {artigo.titulo}")
    print(f"   Fonte: {artigo.site_origem}")
    print(f"   Score: {artigo.relevancia_score}")
    if artigo.data_publicacao:
        print(f"   Data: {artigo.data_publicacao}")
    print(f"   {artigo.resumo[:150]}...")


def print_insight(insight: InsightConteudo, indice: int):
    """Imprime insight analisado."""
    print(f"\n{'─' * 50}")
    print(f"{EMOJIS['lampada']} INSIGHT #{indice}: {insight.artigo_origem.titulo}")
    print(f"   Tema: {insight.tema_principal}")
    print(f"   Urgencia: {insight.urgencia}")
    print(f"   Formatos sugeridos: {', '.join(insight.tipo_conteudo_ideal)}")
    print(f"   Gancho viral: {insight.gancho_viral}")
    print(f"   Angulo B2B: {insight.angulo_b2b}")
    if insight.dados_estatisticas:
        print(f"   Dados encontrados: {len(insight.dados_estatisticas)}")
    print(f"   Pontos-chave: {len(insight.pontos_chave)}")


def print_copy(copy: CopyGerada, indice: int):
    """Imprime uma copy gerada."""
    tipo_emoji = {
        "reels": EMOJIS["fogo"],
        "tiktok": EMOJIS["fogo"],
        "carrossel": EMOJIS["grafico"],
    }
    emoji = tipo_emoji.get(copy.tipo, EMOJIS["estrela"])

    print(f"\n{'=' * 60}")
    print(f"{emoji} COPY #{indice} - {copy.tipo.upper()} ({copy.subtipo})")
    print(f"Fonte: {copy.artigo_fonte}")
    print(f"URL: {copy.url_fonte}")
    print(f"{'=' * 60}")
    print(copy.conteudo)

    if copy.instrucoes:
        print(f"\n{'─' * 40}")
        print(copy.instrucoes)

    if copy.hashtags:
        print(f"\n{EMOJIS['alvo']} Hashtags: {' '.join(copy.hashtags)}")

    print(f"{'=' * 60}\n")


def salvar_resultados(copies: list[CopyGerada], artigos: list[Artigo],
                       output_dir: str):
    """Salva os resultados em arquivos."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Salva copies individuais
    for i, copy in enumerate(copies, 1):
        filename = f"{timestamp}_{copy.tipo}_{copy.subtipo}_{i}.txt"
        filepath = output_path / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"TIPO: {copy.tipo.upper()} ({copy.subtipo})\n")
            f.write(f"FONTE: {copy.artigo_fonte}\n")
            f.write(f"URL: {copy.url_fonte}\n")
            f.write(f"GERADO EM: {datetime.now().isoformat()}\n")
            f.write(f"{'=' * 50}\n\n")
            f.write(copy.conteudo)
            if copy.instrucoes:
                f.write(f"\n\n{'─' * 40}\n")
                f.write(copy.instrucoes)
            if copy.hashtags:
                f.write(f"\n\nHASHTAGS: {' '.join(copy.hashtags)}")

    # Salva relatorio completo em JSON
    relatorio = {
        "gerado_em": datetime.now().isoformat(),
        "total_artigos": len(artigos),
        "total_copies": len(copies),
        "artigos": [
            {
                "titulo": a.titulo,
                "url": a.url,
                "site": a.site_origem,
                "relevancia": a.relevancia_score,
                "data": a.data_publicacao,
            }
            for a in artigos
        ],
        "copies": [
            {
                "tipo": c.tipo,
                "subtipo": c.subtipo,
                "conteudo": c.conteudo,
                "fonte": c.artigo_fonte,
                "url_fonte": c.url_fonte,
                "hashtags": c.hashtags,
            }
            for c in copies
        ],
    }

    relatorio_path = output_path / f"{timestamp}_relatorio.json"
    with open(relatorio_path, "w", encoding="utf-8") as f:
        json.dump(relatorio, f, ensure_ascii=False, indent=2)

    print(f"\n{EMOJIS['check']} Resultados salvos em: {output_path}/")
    print(f"   {len(copies)} copies geradas")
    print(f"   Relatorio: {relatorio_path.name}")

    return output_path


def executar_scraping(args, config: AgentConfig):
    """Executa o fluxo principal de scraping e geracao de copy."""
    scraper = WebScraper(config)
    analisador = AnalisadorConteudo(config)
    copywriter = CopywriterEngine(config)

    artigos = []

    # Modo 1: URLs diretas
    if args.urls:
        print(f"{EMOJIS['mundo']} Acessando {len(args.urls)} URLs...")
        for url in args.urls:
            resultado = scraper.scrape_site(url)
            artigos.extend(resultado)

    # Modo 2: Artigo unico
    elif args.artigo:
        print(f"{EMOJIS['mundo']} Analisando artigo: {args.artigo}")
        artigo = scraper.scrape_url_direta(args.artigo)
        if artigo:
            artigos.append(artigo)
        else:
            print(f"{EMOJIS['warning']} Nao foi possivel extrair o artigo.")
            return

    # Modo 3: Sites padrao
    else:
        print(f"{EMOJIS['mundo']} Varrendo {len(config.sites_padrao)} sites padrao...")
        artigos = scraper.scrape_multiplos_sites()

    if not artigos:
        print(f"\n{EMOJIS['warning']} Nenhum artigo relevante encontrado.")
        return

    # Mostra artigos encontrados
    print(f"\n{EMOJIS['check']} {len(artigos)} artigos relevantes encontrados!\n")
    for i, artigo in enumerate(artigos[:10], 1):
        print_artigo_resumo(artigo, i)

    # Analisa artigos
    print(f"\n{EMOJIS['cerebro']} Analisando conteudo...\n")
    insights = analisador.analisar_multiplos(artigos[:10])  # Top 10

    for i, insight in enumerate(insights, 1):
        print_insight(insight, i)

    # Identifica tendencias
    tendencias = analisador.identificar_tendencias(artigos)
    if tendencias:
        print(f"\n{EMOJIS['grafico']} TENDENCIAS IDENTIFICADAS:")
        for t in tendencias:
            print(f"   {EMOJIS['fogo']} {t.tema} ({t.frequencia} artigos, score medio: {t.relevancia_media:.1f})")
            print(f"      {t.resumo_tendencia[:200]}")

    # Gera copies
    print(f"\n{EMOJIS['foguete']} Gerando copies...\n")
    todas_copies = []
    for insight in insights:
        copies = copywriter.gerar_todas_copies(insight)
        todas_copies.extend(copies)

    if not todas_copies:
        print(f"{EMOJIS['warning']} Nenhuma copy gerada.")
        return

    # Mostra copies geradas
    for i, copy in enumerate(todas_copies, 1):
        print_copy(copy, i)

    # Salva resultados
    output_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        config.output_dir,
    )
    salvar_resultados(todas_copies, artigos, output_dir)

    # Resumo final
    print(f"\n{'=' * 60}")
    print(f"{EMOJIS['coroa']} RESUMO DA SESSAO")
    print(f"{'=' * 60}")
    print(f"   Artigos analisados: {len(artigos)}")
    print(f"   Insights gerados: {len(insights)}")
    print(f"   Copies criadas: {len(todas_copies)}")

    tipos_count = {}
    for c in todas_copies:
        tipos_count[c.tipo] = tipos_count.get(c.tipo, 0) + 1
    for tipo, count in tipos_count.items():
        print(f"     - {tipo}: {count}")

    if tendencias:
        print(f"   Tendencias detectadas: {len(tendencias)}")
    print(f"{'=' * 60}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Web Scraping Agent - Pesquisa e Copywriting B2B",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python -m web_scraping_agent
  python -m web_scraping_agent --urls https://techcrunch.com https://tecnoblog.net
  python -m web_scraping_agent --artigo https://site.com/artigo-especifico
  python -m web_scraping_agent --max-artigos 10 --verbose
        """,
    )

    parser.add_argument(
        "--urls", nargs="+", metavar="URL",
        help="URLs especificas para fazer scraping",
    )
    parser.add_argument(
        "--artigo", metavar="URL",
        help="URL de um artigo especifico para analisar",
    )
    parser.add_argument(
        "--max-artigos", type=int, default=5,
        help="Maximo de artigos por site (default: 5)",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Modo verboso (mais detalhes no log)",
    )
    parser.add_argument(
        "--output", "-o", default="output",
        help="Diretorio de saida (default: output/)",
    )

    args = parser.parse_args()

    setup_logging(args.verbose)
    print_header()

    # Configura o agente
    config = AgentConfig()
    config.max_artigos_por_site = args.max_artigos
    config.output_dir = args.output

    try:
        executar_scraping(args, config)
    except KeyboardInterrupt:
        print(f"\n{EMOJIS['pare']} Execucao interrompida pelo usuario.")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Erro inesperado: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
