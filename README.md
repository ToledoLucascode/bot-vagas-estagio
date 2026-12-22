# 🤖 Bot de Vagas de Estágio

Bot em Python que monitora vagas de estágio, filtra pelas minhas regras
(bolsa mínima e área de interesse) e avisa só as vagas **novas** — sem
repetir alerta de vaga já avisada.

Projeto pessoal de aprendizado em automação, criado enquanto busco meu
primeiro estágio em TI. Sou estudante de Análise e Desenvolvimento de
Sistemas (UFBRA) e uso Python, JavaScript, Excel e Power BI.

## Como funciona

Toda automação tem três partes, e o bot segue esse desenho:

| Parte | No bot |
|---|---|
| **Gatilho** | Rodar o script (pode ser agendado, ex.: algumas vezes ao dia) |
| **Processamento** | `combina_com_as_regras()` aplica bolsa mínima + palavras-chave |
| **Ação** | `avisar()` mostra a vaga e grava o ID para não repetir |

## Como rodar

Só precisa de Python 3, sem instalar nenhuma biblioteca:

```bash
git clone https://github.com/ToledoLucascode/bot-vagas-estagio.git
cd bot-vagas-estagio
python bot.py
```

Rode duas vezes seguidas: na segunda, nenhuma vaga se repete, porque os
IDs já avisados ficam salvos em `vagas_ja_avisadas.json`.

## Configuração

As regras ficam em `config.json`, sem mexer no código:

```json
{
  "bolsa_minima": 1900,
  "palavras_chave": ["ti", "dados", "python", "automacao", "power bi"]
}
```

## Testes

```bash
python -m unittest discover tests
```

## Estrutura

```
bot-vagas-estagio/
├── bot.py               # o bot (gatilho, filtro e aviso)
├── config.json          # bolsa mínima e palavras-chave
├── vagas_exemplo.json   # vagas de exemplo para testar
└── tests/
    └── test_bot.py      # testes das regras de filtro
```

## Roadmap

- [x] Filtro por bolsa mínima e palavras-chave
- [x] Memória de vagas já avisadas (sem alertas repetidos)
- [x] Configuração separada do código (`config.json`)
- [x] Testes automatizados das regras
- [ ] Buscar vagas reais (feed RSS / API de vagas)
- [ ] Avisar pelo Telegram
- [ ] Agendar execução automática (GitHub Actions)

## Licença

MIT — veja [LICENSE](LICENSE).
