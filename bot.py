"""
Bot de vagas - projeto de aprendizado do Lucas
==============================================
Este bot mostra as 3 partes de qualquer automacao:

  1. GATILHO:        rodar o script (depois da pra agendar de hora em hora)
  2. PROCESSAMENTO:  filtrar as vagas pelas regras do Lucas
                     (bolsa >= R$ 1.900, area de TI/dados/automacao)
  3. ACAO:           avisar as vagas novas que passaram no filtro
                     e guardar quais ja foram avisadas (pra nao repetir)

Por enquanto as vagas vem de um arquivo de exemplo (vagas_exemplo.json).
O proximo passo do aprendizado e trocar esse arquivo por dados reais,
por exemplo lendo um feed RSS ou uma API de vagas.

Nao precisa instalar nada: usa so a biblioteca padrao do Python.
Rodar com:  python bot.py
"""

import json
import os
import re

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_VAGAS = os.path.join(PASTA, "vagas_exemplo.json")
ARQUIVO_VISTAS = os.path.join(PASTA, "vagas_ja_avisadas.json")

# ---- Regras de filtro: ficam no config.json, sem mexer no codigo ----
ARQUIVO_CONFIG = os.path.join(PASTA, "config.json")


def carregar_config():
    with open(ARQUIVO_CONFIG, encoding="utf-8") as f:
        return json.load(f)


CONFIG = carregar_config()
BOLSA_MINIMA = CONFIG["bolsa_minima"]
PALAVRAS_CHAVE = CONFIG["palavras_chave"]


def carregar_vagas():
    """GATILHO/fonte: le a lista de vagas (hoje, do arquivo de exemplo)."""
    with open(ARQUIVO_VAGAS, encoding="utf-8") as f:
        return json.load(f)


def carregar_ja_avisadas():
    """Memoria do bot: IDs das vagas que ja foram avisadas antes."""
    if os.path.exists(ARQUIVO_VISTAS):
        with open(ARQUIVO_VISTAS, encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def salvar_ja_avisadas(ids):
    with open(ARQUIVO_VISTAS, "w", encoding="utf-8") as f:
        json.dump(sorted(ids), f, ensure_ascii=False, indent=2)


def combina_com_as_regras(vaga):
    """PROCESSAMENTO: aplica as regras de filtro numa vaga."""
    if vaga["bolsa"] < BOLSA_MINIMA:
        return False
    texto = (vaga["titulo"] + " " + vaga["descricao"]).lower()
    # \b = limite de palavra: evita "ti" casar dentro de "administrativo"
    return any(re.search(rf"\b{re.escape(palavra)}\b", texto)
               for palavra in PALAVRAS_CHAVE)


def avisar(vaga):
    """ACAO: por enquanto imprime na tela. Depois pode virar
    mensagem no Telegram, e-mail, planilha etc."""
    print("\nVAGA NOVA ENCONTRADA!")
    print(f"  {vaga['titulo']} - {vaga['empresa']}")
    print(f"  Bolsa: R$ {vaga['bolsa']} | {vaga['local']} ({vaga['formato']})")
    print(f"  Link: {vaga['link']}")


def main():
    vagas = carregar_vagas()
    ja_avisadas = carregar_ja_avisadas()
    novas = 0

    for vaga in vagas:
        if vaga["id"] in ja_avisadas:
            continue  # ja avisou antes, nao repete
        if combina_com_as_regras(vaga):
            avisar(vaga)
            ja_avisadas.add(vaga["id"])
            novas += 1

    salvar_ja_avisadas(ja_avisadas)
    print(f"\nBot terminou: {len(vagas)} vagas analisadas, "
          f"{novas} nova(s) avisada(s).")
    if novas == 0:
        print("Roda de novo pra ver: ele nao repete vaga ja avisada.")


if __name__ == "__main__":
    main()
