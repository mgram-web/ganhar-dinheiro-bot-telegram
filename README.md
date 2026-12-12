<p align="center">
  <a href="https://mgram.biz/pt?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=banner"><img src="assets/banner.png" alt="Ganhe dinheiro com seu bot do Telegram" width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/mgram-web/ganhar-dinheiro-bot-telegram/actions/workflows/ci.yml"><img alt="tests" src="https://github.com/mgram-web/ganhar-dinheiro-bot-telegram/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-f2c94c?labelColor=111111">
  <img alt="aiogram 3" src="https://img.shields.io/badge/aiogram-3.x-f2c94c?labelColor=111111">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-f2c94c?labelColor=111111"></a>
  <a href="https://t.me/mgram?start=gh_b_pt_badge"><img alt="@mgram" src="https://img.shields.io/badge/Telegram-@mgram-f2c94c?labelColor=111111&logo=telegram&logoColor=white"></a>
</p>

# Ganhe dinheiro com seu bot do Telegram

**Um modelo pronto para o seu bot do Telegram gerar renda — em um único arquivo Python.**

Este repositório conecta o seu bot do Telegram à rede de anúncios [MGRAM](https://mgram.biz/pt?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=lead). Antes de responder, o bot mostra **tarefas de patrocinadores** (entrar em um canal, iniciar um bot) — é a inscrição obrigatória; depois de uma resposta útil, mostra um **Reply Ad** curto. Você recebe **70% de cada anúncio**, com saques em USDT: as tarefas de patrocinadores funcionam logo após a aprovação do bot (a partir de 10 usuários ativos) e os Reply Ads, a partir de 50 usuários. Se o MGRAM não responder ou não houver tarefas, o usuário segue normalmente — o seu bot nunca quebra.

**Não programa?** Conecte o seu bot pelo token no @mgram e o MGRAM faz o resto: encontra os anunciantes, revisa os anúncios e os mostra aos usuários do bot. Você não escreve código nem muda nada no bot: [como funciona](https://mgram.biz/pt/monetizar-bot-telegram-sem-programar?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=nocode).

## O que tem aqui

| | |
|---|---|
| [`mgram_gate.py`](mgram_gate.py) | Toda a integração: cliente da API, barreira para aiogram 3, botão «Verificar», Reply Ads |
| [`bot.py`](bot.py) | Um bot funcionando: barreira em uma linha, anúncio após a resposta |
| [`tests/`](tests/) | Testes do cliente e da barreira, a cada push |
| [`.env.example`](.env.example) | As duas chaves necessárias |

## Como funciona

| Passo | O que o usuário vê | Chamada à API |
|:---:|---|---|
| 1 | Escreve para o seu bot | — |
| 2 | Botões dos patrocinadores e «Verificar» | `POST /tasks` |
| 3 | Toca em «Verificar» e ganha acesso | `POST /tasks/check` |
| 4 | A resposta do seu bot | — |
| 5 | Um anúncio curto do seu bot | `POST /reply-ads/show` |

Como a API funciona, passo a passo (em inglês): [Telegram bot monetization API](https://mgram.biz/en/blog/telegram-bot-monetization-api?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=apiguide).

## Começo rápido

1. Conecte seu bot no [@mgram](https://t.me/mgram?start=add_token-gh_b_pt) — envie o token do @BotFather (a mensagem é apagada na hora).
2. No @mgram: **My resources** → seu bot → **Tasks API for your bot users ›** → **API key and docs ›** — copie a chave.
3. Rode:

```bash
git clone https://github.com/mgram-web/ganhar-dinheiro-bot-telegram
cd ganhar-dinheiro-bot-telegram
pip install -r requirements.txt
BOT_TOKEN=123:ABC MGRAM_API_KEY=your_key python bot.py
```

```python
from mgram_gate import MgramClient, MgramGate

gate = MgramGate(MgramClient(MGRAM_API_KEY))
gate.setup(dp)               # tarefas de patrocinadores antes da resposta
...
await gate.show_ad(message)  # um anúncio após a resposta útil
```

## Quanto você ganha

| Formato | A partir de | Você recebe |
|---|---|---|
| Tarefas de patrocinadores | 10 usuários ativos, após a aprovação | por inscrição ou início confirmado pelo Telegram |
| Reply Ads (ativados no @mgram) | 50 usuários | a cada 1.000 impressões entregues |
| Disparos (configurados no @mgram) | 50 usuários | por mensagem entregue |

Valores atuais: [mgram.biz/pt/monetizar-bot-telegram](https://mgram.biz/pt/monetizar-bot-telegram?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=rates). Fazendas e repetições nunca são pagas. Hoje a maioria das campanhas vem de anunciantes que falam russo.

## Configurações

| Parâmetro | Padrão | O que faz |
|---|---|---|
| `skip_ttl` | 600 | segundos sem verificar de novo quem já passou |
| `skip_commands` | `("/help",)` | comandos que nunca passam pela barreira |
| `texts` | `TEXTS` | os textos da janela no idioma do seu bot |

## Perguntas frequentes

<details><summary><b>Pode quebrar meu bot?</b></summary>

Não. Qualquer erro ou demora da API do MGRAM significa «deixar o usuário passar».

</details>
<details><summary><b>Meu token fica seguro?</b></summary>

A mensagem com o token é apagada na hora e você pode gerar outro no @BotFather quando quiser. A chave da API fica só no seu servidor.

</details>
<details><summary><b>Como recebo?</b></summary>

No CryptoBot ou em USDT na rede TON, sem documentos.

</details>
<details><summary><b>Preciso de um bot grande?</b></summary>

Não. Para ser aprovado, o bot precisa de pelo menos 10 usuários ativos; as tarefas de patrocinadores funcionam logo depois, e Reply Ads e disparos começam com 50 usuários.

</details>

## Em outros idiomas

[English](https://github.com/mgram-web/telegram-bot-monetization) &nbsp;·&nbsp; [Русский](https://github.com/mgram-web/monetizaciya-telegram-bota) &nbsp;·&nbsp; [Español](https://github.com/mgram-web/monetizar-bot-telegram) &nbsp;·&nbsp; [Bahasa Indonesia](https://github.com/mgram-web/monetisasi-bot-telegram) &nbsp;·&nbsp; [Türkçe](https://github.com/mgram-web/telegram-bot-para-kazanma)

## Contato

| | |
|---|---|
| Bot | [@mgram](https://t.me/mgram?start=gh_b_pt_contacts) |
| Suporte | [support@mgram.biz](mailto:support@mgram.biz) |
| Site | [mgram.biz](https://mgram.biz/pt?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=contacts) |
| Referência da API | [api.mgram.biz](https://api.mgram.biz/?utm_source=github&utm_medium=ganhar-dinheiro-bot-telegram&utm_campaign=pt&utm_content=contacts) · [OpenAPI](https://mgram.biz/openapi.json) |
| SDK Python | [mgram-sdk](https://github.com/mgram-web/mgram-sdk) |
| Telegram | [@mgram_channel](https://t.me/mgram_channel) · [@mgram_chat](https://t.me/mgram_chat) |

<sub>MIT © MGRAM</sub>
