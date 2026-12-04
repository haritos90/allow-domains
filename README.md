# Списки доменов для блокировки

Поможем провайдерам в эпоху дефицита сетевого оборудования: самостоятельно заблокируем ресурсы на своих роутерах и, таким образом, снизим нагрузку на их оборудование!

Зарубежные сервисы пусть знают, что их ресурсы никому не нужны и мы сами у себя их блокируем!

Проект основан на [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains). В оригинале нельзя распределить сервисы по разным секциям Podkop — здесь это реализовано через Minus-файлы либо вручную собирая группы из непересакающихся доменов.  
Списки сделаны для роутеров под OpenWRT (Podkop/sing-box) и iPhone (Shadowrocket).

## Legal Notice

This software is intended for development, testing, and research purposes only.

The author does not provide any guarantees regarding:

- availability of network access
- compatibility with specific services
- compliance with any external restrictions

Users are solely responsible for how they use this software and must comply with applicable laws.

## Usage Restrictions

This software is not intended to be used for bypassing access restrictions or violating applicable laws. The author does not support or encourage such use.

---

## Форматы файлов

| Формат               | Расширение       | Совместимость                            |
| -------------------- | ---------------- | ---------------------------------------- |
| Домены / подсети     | `.lst`           | Podkop, dnsmasq, sing-box, универсальный |
| Surge / Shadowrocket | `-surge.list`    | Shadowrocket (iPhone), Surge, Stash      |
| Sing-box rule-set    | `.srs` + `.json` | sing-box, Hiddify                        |

Рядом с каждым `.lst` лежат те же записи в других форматах: `-surge.list` (Shadowrocket/Surge) и sing-box rule-set `.srs` с исходным `.json`. Surge-формат — это `DOMAIN-SUFFIX,example.com` (домены) или `IP-CIDR,x.x.x.x/y` / `IP-CIDR6,x::/y` (подсети).

## Как устроены списки

Списки состоят из групп доменов и связанных с ними подсетей.

Все домены хранятся в `domains.csv`. Скрипт `convert.py` генерирует из него все `.lst`, `-surge.list` и sing-box `.srs`/`.json` файлы, включая Minus-файлы.

Не все сервисы можно полностью заблокировать по доменам, некоторые обращаются к своим серверам напрямую по фиксированным IP, минуя DNS. Для таких сервисов одних доменов недостаточно: нужно дополнительно блокировать трафик по IP через поле **Remote Subnet Lists** в Podkop. Скрипт `get-subnets.py` получает актуальные IP-диапазоны из официальных источников (RIPE, Cloudflare, Telegram) и создает списки подсетей.

У 6 доменных категорий есть соответствующие списки IP-подсетей; для них предусмотрены и доменные, и subnet Minus-файлы — чтобы при разбивке по секциям Podkop домены и IP-диапазоны оставались согласованными.

`Minus/minus-NN-*` — всё, кроме одной категории. `Minus2/<первая категория>/minus-NN-MM-*` — всё, кроме двух категорий сразу (у Minus2 нет `.srs`, только `.lst`, `-surge.list` и `.json`).

Отдельно есть категория **Zscaler** — только IP-подсети, без доменов. Zscaler Client Connector (ZIA-туннель и ZPA) гонит трафик на IP узлов/брокеров, а реальные домены спрятаны внутри TLS/DTLS-туннеля — поэтому ловить его можно только по IP-диапазонам. Для неё есть subnet Minus-файлы.

Отдельно есть категория **Hosters-IP-Blocked** — сайты, которые ограничивают не страну, а сами адреса хостингов и дата-центров. Пример — `adr.it`: CloudFront отвечает `403 Request blocked` с любого арендованного сервера (offshore, Hetzner, RU), но пропускает обычные пользовательские адреса. Через VPN-выход такой сайт не открыть, поэтому список вынесен отдельно: вместе с парным `minus-21-hosters-ip-blocked` он позволяет завести отдельную секцию Podkop, направленную на чистый резидентный не-РФ адрес.

Для категорий, к которым нет списков подсетей, блокировка возможна просто по доменному имени.

## Категории

| #   | Категория          | Описание                                                                              | lst                                                                                                                                                                                                                                                                                                              | surge                                                                                                                                                                                                                                                                                                                                 | srs                                                                                                                                                                                                                                                                                                              | json                                                                                                                                                                                                                                                                                                                |
| --- | ------------------ | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 01  | YouTube            | YouTube и сопутствующие домены                                                        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube-surge.list)                                                                                                                                                                                                                            | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.srs)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.json)                                                                                                                                                                                                                |
| 02  | Discord            | Discord                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst)                                                                                                         | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord-surge.list)                                                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.srs)                                                                                                         | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.json)                                                                                                          |
| 03  | Meta\*             | Facebook, Instagram, WhatsApp                                                         | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst)             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta-surge.list)             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.srs)             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.json)             |
| 04  | Telegram           | Telegram                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram-surge.list) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.srs) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.json) |
| 05  | Twitter / X / Grok | Twitter, X, Grok                                                                      | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst)    | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter-surge.list)    | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.srs)    | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.json)    |
| 06  | Google AI          | Google Gemini и AI-инструменты Google                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst)                                                                                                                                                                                                            | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai-surge.list)                                                                                                                                                                                                                          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.srs)                                                                                                                                                                                                            | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.json)                                                                                                                                                                                                              |
| 07  | Google Play        | Google Play                                                                           | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst)                                                                                                                                                                                                          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play-surge.list)                                                                                                                                                                                                                        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.srs)                                                                                                                                                                                                          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.json)                                                                                                                                                                                                            |
| 08  | Google Meet        | Google Meet                                                                           | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst)                                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet-surge.list)                                                                                                        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.srs)                                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.json)                                                                                                  |
| 09  | TikTok             | TikTok                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok-surge.list)                                                                                                                                                                                                                             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.srs)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.json)                                                                                                                                                                                                                 |
| 10  | HDRezka            | HDRezka и зеркала                                                                     | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka-surge.list)                                                                                                                                                                                                                            | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.srs)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.json)                                                                                                                                                                                                                |
| 11  | Roblox             | Roblox                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox-surge.list)                                                                                                                                                                                                                             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.srs)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.json)                                                                                                                                                                                                                 |
| 12  | OpenAI             | OpenAI, ChatGPT, Sora                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai-surge.list)                                                                                                                                                                                                                             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.srs)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.json)                                                                                                                                                                                                                 |
| 13  | Claude             | Anthropic, Claude                                                                     | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude-surge.list)                                                                                                                                                                                                                             | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.srs)                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.json)                                                                                                                                                                                                                 |
| 14  | H.O.D.C.A.         | Инфраструктурные провайдеры: Hetzner, OVH, DigitalOcean, Cloudflare, AWS и др.        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst)          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca-surge.list) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca-surge.list)          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.srs) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.srs)          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.json) · [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.json)          |
| 15  | RU-IP-Blocked      | Сайты, ограничившие доступ из России                                                  | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst)                                                                                                                                                                                                        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked-surge.list)                                                                                                                                                                                                                      | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.srs)                                                                                                                                                                                                        | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.json)                                                                                                                                                                                                          |
| 16  | News               | Новостные сайты                                                                       | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst)                                                                                                                                                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news-surge.list)                                                                                                                                                                                                                               | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.srs)                                                                                                                                                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.json)                                                                                                                                                                                                                   |
| 17  | Anime              | Аниме                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst)                                                                                                                                                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime-surge.list)                                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.srs)                                                                                                                                                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.json)                                                                                                                                                                                                                  |
| 18  | Adult              | Для взрослых                                                                          | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst)                                                                                                                                                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult-surge.list)                                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.srs)                                                                                                                                                                                                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.json)                                                                                                                                                                                                                  |
| 19  | Blocked            | Всё остальное — домены, не вошедшие в другие категории                                | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked-surge.list)                                                                                                                                                                                                                            | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.srs)                                                                                                                                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.json)                                                                                                                                                                                                                |
| 20  | Zscaler            | Zscaler Client Connector (ZIA/ZPA) — узлы и брокеры, только по IP                     | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst)                                                                                                          | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler-surge.list)                                                                                                                 | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.srs)                                                                                                          | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.json)                                                                                                           |
| 21  | Hosters-IP-Blocked | Сайты, блокирующие IP хостингов и дата-центров — нужен чистый резидентный не-РФ адрес | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst)                                                                                                                                                                                                   | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked-surge.list)                                                                                                                                                                                                                 | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.srs)                                                                                                                                                                                                   | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.json)                                                                                                                                                                                                     |
| 22  | Google             | Аккаунт Google и общие сервисы Google: вход и токены (нужны YouTube, Google AI, Play, Meet) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google-surge.list) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.srs) | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.json) |

## Сводные списки

| Список         | Описание                                                             | lst                                                                                                                                                                                       | surge                                                                                                                                                                                                   | srs                                                                                                                                                                                       | json                                                                                                                                                                                        |
| -------------- | -------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Все домены     | Все категории, кроме russia-outside                                  | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all.lst)                                                                                           | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all-surge.list)                                                                                                  | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all.srs)                                                                                           | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all.json)                                                                                            |
| Все подсети    | Discord, Meta\*, Telegram, Twitter, Google Meet, H.O.D.C.A., Zscaler | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all-surge.list) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all-surge.list) | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.srs) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.srs) | [ipv4](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.json) · [ipv6](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.json) |
| russia-outside | Российские сервисы, доступные только из РФ                           | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-outside.lst)                                                                                       | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-outside-surge.list)                                                                                              | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-outside.srs)                                                                                       | [domains](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-outside.json)                                                                                        |

## Сценарии блокировки

### В России

Выберите схему по числу секций Podkop: одна секция на всё, или одна-две категории в отдельных секциях, а всё остальное — в `main`. Для каждой секции указаны все поля: **Remote Domain Lists** и **Remote Subnet Lists** (IPv4 и IPv6 добавляются в одно поле). «—» — поле оставить пустым. Для блокировки в секции выбрать connection type Block.

Важно: для сервисов с IP-подсетями нужно настраивать оба поля. Если указать только домены, трафик приложения, которое использует фиксированные IP, обойдёт правило. Minus- и Minus2-файлы обеспечивают согласованность: домены и IP-диапазоны в секциях не пересекаются и вместе полностью покрывают весь список.

<!-- schemes:begin -->

<details>
<summary><b>Одна секция — всё сразу</b></summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [russia-all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |

</details>

<details>
<summary><b>Две секции — одна категория отдельно</b></summary>

<details>
<summary>01 youtube</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-01-youtube.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |

</details>

<details>
<summary>02 discord</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |

</details>

<details>
<summary>03 meta</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |

</details>

<details>
<summary>04 telegram</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |

</details>

<details>
<summary>05 twitter</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |

</details>

<details>
<summary>06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-06-google-ai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-07-google-play.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-09-tiktok.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-10-hdrezka.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-11-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-12-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-13-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-15-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-16-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-17-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-18-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-19-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [russia-all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-all.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-21-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-22-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary><b>Три секции — две категории отдельно</b> (первой выбрать категорию с меньшим номером)</summary>

<details>
<summary>01 youtube</summary>

<details>
<summary>01 youtube + 02 discord</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-02-youtube-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-02-youtube-discord.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |

</details>

<details>
<summary>01 youtube + 03 meta</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-03-youtube-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-03-youtube-meta.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |

</details>

<details>
<summary>01 youtube + 04 telegram</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-04-youtube-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-04-youtube-telegram.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |

</details>

<details>
<summary>01 youtube + 05 twitter</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-05-youtube-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-05-youtube-twitter.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |

</details>

<details>
<summary>01 youtube + 06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-06-youtube-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-06-youtube-google-ai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>01 youtube + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-07-youtube-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-07-youtube-google-play.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>01 youtube + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-08-youtube-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-08-youtube-google-meet.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>01 youtube + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-09-youtube-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-09-youtube-tiktok.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>01 youtube + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-10-youtube-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-10-youtube-hdrezka.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>01 youtube + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-11-youtube-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-11-youtube-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>01 youtube + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-12-youtube-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-12-youtube-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>01 youtube + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-13-youtube-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-13-youtube-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>01 youtube + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-14-youtube-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-14-youtube-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>01 youtube + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-15-youtube-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-15-youtube-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>01 youtube + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-16-youtube-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-16-youtube-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>01 youtube + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-17-youtube-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-17-youtube-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>01 youtube + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-18-youtube-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-18-youtube-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>01 youtube + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-19-youtube-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-19-youtube-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>01 youtube + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-01-youtube.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>01 youtube + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-21-youtube-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-21-youtube-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>01 youtube + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-01-22-youtube-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/01-youtube/minus-01-22-youtube-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 01 youtube | [01-youtube.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>02 discord</summary>

<details>
<summary>02 discord + 03 meta</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-03-discord-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-03-discord-meta.lst) | [minus-02-03-discord-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-03-discord-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |

</details>

<details>
<summary>02 discord + 04 telegram</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-04-discord-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-04-discord-telegram.lst) | [minus-02-04-discord-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-04-discord-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |

</details>

<details>
<summary>02 discord + 05 twitter</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-05-discord-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-05-discord-twitter.lst) | [minus-02-05-discord-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-05-discord-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |

</details>

<details>
<summary>02 discord + 06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-06-discord-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-06-discord-google-ai.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>02 discord + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-07-discord-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-07-discord-google-play.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>02 discord + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-08-discord-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-08-discord-google-meet.lst) | [minus-02-08-discord-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-08-discord-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>02 discord + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-09-discord-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-09-discord-tiktok.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>02 discord + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-10-discord-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-10-discord-hdrezka.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>02 discord + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-11-discord-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-11-discord-roblox.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>02 discord + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-12-discord-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-12-discord-openai.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>02 discord + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-13-discord-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-13-discord-claude.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>02 discord + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-14-discord-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-14-discord-hodca.lst) | [minus-02-14-discord-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-14-discord-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>02 discord + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-15-discord-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-15-discord-ru-ip-blocked.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>02 discord + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-16-discord-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-16-discord-news.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>02 discord + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-17-discord-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-17-discord-anime.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>02 discord + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-18-discord-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-18-discord-adult.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>02 discord + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-19-discord-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-19-discord-blocked.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>02 discord + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord.lst) | [minus-02-20-discord-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-20-discord-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>02 discord + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-21-discord-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-21-discord-hosters-ip-blocked.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>02 discord + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-02-22-discord-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/02-discord/minus-02-22-discord-google.lst) | [minus-02-discord-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-02-discord-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 02 discord | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/02-discord.lst) | [02-discord.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/02-discord.lst) | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>03 meta</summary>

<details>
<summary>03 meta + 04 telegram</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-04-meta-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-04-meta-telegram.lst) | [minus-03-04-meta-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-04-meta-telegram-v4.lst) | [minus-03-04-meta-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-04-meta-telegram-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |

</details>

<details>
<summary>03 meta + 05 twitter</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-05-meta-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-05-meta-twitter.lst) | [minus-03-05-meta-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-05-meta-twitter-v4.lst) | [minus-03-05-meta-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-05-meta-twitter-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |

</details>

<details>
<summary>03 meta + 06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-06-meta-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-06-meta-google-ai.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>03 meta + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-07-meta-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-07-meta-google-play.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>03 meta + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-08-meta-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-08-meta-google-meet.lst) | [minus-03-08-meta-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-08-meta-google-meet-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>03 meta + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-09-meta-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-09-meta-tiktok.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>03 meta + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-10-meta-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-10-meta-hdrezka.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>03 meta + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-11-meta-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-11-meta-roblox.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>03 meta + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-12-meta-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-12-meta-openai.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>03 meta + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-13-meta-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-13-meta-claude.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>03 meta + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-14-meta-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-14-meta-hodca.lst) | [minus-03-14-meta-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-14-meta-hodca-v4.lst) | [minus-03-14-meta-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-14-meta-hodca-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>03 meta + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-15-meta-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-15-meta-ru-ip-blocked.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>03 meta + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-16-meta-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-16-meta-news.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>03 meta + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-17-meta-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-17-meta-anime.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>03 meta + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-18-meta-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-18-meta-adult.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>03 meta + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-19-meta-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-19-meta-blocked.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>03 meta + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta.lst) | [minus-03-20-meta-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-20-meta-zscaler-v4.lst) | [minus-03-20-meta-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-20-meta-zscaler-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>03 meta + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-21-meta-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-21-meta-hosters-ip-blocked.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>03 meta + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-03-22-meta-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/03-meta/minus-03-22-meta-google.lst) | [minus-03-meta-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v4.lst) | [minus-03-meta-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-03-meta-v6.lst) |
| 03 meta | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/03-meta.lst) | [03-meta.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/03-meta.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>04 telegram</summary>

<details>
<summary>04 telegram + 05 twitter</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-05-telegram-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-05-telegram-twitter.lst) | [minus-04-05-telegram-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-05-telegram-twitter-v4.lst) | [minus-04-05-telegram-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-05-telegram-twitter-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |

</details>

<details>
<summary>04 telegram + 06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-06-telegram-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-06-telegram-google-ai.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>04 telegram + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-07-telegram-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-07-telegram-google-play.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>04 telegram + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-08-telegram-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-08-telegram-google-meet.lst) | [minus-04-08-telegram-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-08-telegram-google-meet-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>04 telegram + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-09-telegram-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-09-telegram-tiktok.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>04 telegram + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-10-telegram-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-10-telegram-hdrezka.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>04 telegram + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-11-telegram-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-11-telegram-roblox.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>04 telegram + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-12-telegram-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-12-telegram-openai.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>04 telegram + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-13-telegram-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-13-telegram-claude.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>04 telegram + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-14-telegram-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-14-telegram-hodca.lst) | [minus-04-14-telegram-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-14-telegram-hodca-v4.lst) | [minus-04-14-telegram-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-14-telegram-hodca-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>04 telegram + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-15-telegram-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-15-telegram-ru-ip-blocked.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>04 telegram + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-16-telegram-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-16-telegram-news.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>04 telegram + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-17-telegram-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-17-telegram-anime.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>04 telegram + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-18-telegram-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-18-telegram-adult.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>04 telegram + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-19-telegram-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-19-telegram-blocked.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>04 telegram + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram.lst) | [minus-04-20-telegram-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-20-telegram-zscaler-v4.lst) | [minus-04-20-telegram-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-20-telegram-zscaler-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>04 telegram + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-21-telegram-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-21-telegram-hosters-ip-blocked.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>04 telegram + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-04-22-telegram-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/04-telegram/minus-04-22-telegram-google.lst) | [minus-04-telegram-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v4.lst) | [minus-04-telegram-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-04-telegram-v6.lst) |
| 04 telegram | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.lst) | [04-telegram.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>05 twitter</summary>

<details>
<summary>05 twitter + 06 google-ai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-06-twitter-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-06-twitter-google-ai.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |

</details>

<details>
<summary>05 twitter + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-07-twitter-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-07-twitter-google-play.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>05 twitter + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-08-twitter-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-08-twitter-google-meet.lst) | [minus-05-08-twitter-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-08-twitter-google-meet-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>05 twitter + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-09-twitter-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-09-twitter-tiktok.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>05 twitter + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-10-twitter-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-10-twitter-hdrezka.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>05 twitter + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-11-twitter-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-11-twitter-roblox.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>05 twitter + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-12-twitter-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-12-twitter-openai.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>05 twitter + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-13-twitter-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-13-twitter-claude.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>05 twitter + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-14-twitter-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-14-twitter-hodca.lst) | [minus-05-14-twitter-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-14-twitter-hodca-v4.lst) | [minus-05-14-twitter-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-14-twitter-hodca-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>05 twitter + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-15-twitter-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-15-twitter-ru-ip-blocked.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>05 twitter + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-16-twitter-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-16-twitter-news.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>05 twitter + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-17-twitter-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-17-twitter-anime.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>05 twitter + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-18-twitter-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-18-twitter-adult.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>05 twitter + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-19-twitter-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-19-twitter-blocked.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>05 twitter + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter.lst) | [minus-05-20-twitter-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-20-twitter-zscaler-v4.lst) | [minus-05-20-twitter-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-20-twitter-zscaler-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>05 twitter + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-21-twitter-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-21-twitter-hosters-ip-blocked.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>05 twitter + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-05-22-twitter-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/05-twitter/minus-05-22-twitter-google.lst) | [minus-05-twitter-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v4.lst) | [minus-05-twitter-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-05-twitter-v6.lst) |
| 05 twitter | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/05-twitter.lst) | [05-twitter.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/05-twitter.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>06 google-ai</summary>

<details>
<summary>06 google-ai + 07 google-play</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-07-google-ai-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-07-google-ai-google-play.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-08-google-ai-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-08-google-ai-google-meet.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>06 google-ai + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-09-google-ai-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-09-google-ai-tiktok.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-10-google-ai-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-10-google-ai-hdrezka.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-11-google-ai-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-11-google-ai-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-12-google-ai-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-12-google-ai-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-13-google-ai-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-13-google-ai-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-14-google-ai-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-14-google-ai-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>06 google-ai + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-15-google-ai-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-15-google-ai-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-16-google-ai-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-16-google-ai-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-17-google-ai-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-17-google-ai-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-18-google-ai-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-18-google-ai-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-19-google-ai-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-19-google-ai-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-06-google-ai.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>06 google-ai + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-21-google-ai-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-21-google-ai-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>06 google-ai + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-06-22-google-ai-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/06-google-ai/minus-06-22-google-ai-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 06 google-ai | [06-google-ai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/06-google-ai.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>07 google-play</summary>

<details>
<summary>07 google-play + 08 google-meet</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-08-google-play-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-08-google-play-google-meet.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |

</details>

<details>
<summary>07 google-play + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-09-google-play-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-09-google-play-tiktok.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>07 google-play + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-10-google-play-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-10-google-play-hdrezka.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>07 google-play + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-11-google-play-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-11-google-play-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>07 google-play + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-12-google-play-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-12-google-play-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>07 google-play + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-13-google-play-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-13-google-play-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>07 google-play + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-14-google-play-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-14-google-play-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>07 google-play + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-15-google-play-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-15-google-play-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>07 google-play + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-16-google-play-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-16-google-play-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>07 google-play + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-17-google-play-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-17-google-play-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>07 google-play + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-18-google-play-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-18-google-play-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>07 google-play + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-19-google-play-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-19-google-play-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>07 google-play + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-07-google-play.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>07 google-play + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-21-google-play-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-21-google-play-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>07 google-play + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-07-22-google-play-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/07-google-play/minus-07-22-google-play-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 07 google-play | [07-google-play.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/07-google-play.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>08 google-meet</summary>

<details>
<summary>08 google-meet + 09 tiktok</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-09-google-meet-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-09-google-meet-tiktok.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-10-google-meet-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-10-google-meet-hdrezka.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-11-google-meet-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-11-google-meet-roblox.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-12-google-meet-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-12-google-meet-openai.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-13-google-meet-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-13-google-meet-claude.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-14-google-meet-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-14-google-meet-hodca.lst) | [minus-08-14-google-meet-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-14-google-meet-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>08 google-meet + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-15-google-meet-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-15-google-meet-ru-ip-blocked.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-16-google-meet-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-16-google-meet-news.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-17-google-meet-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-17-google-meet-anime.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-18-google-meet-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-18-google-meet-adult.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-19-google-meet-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-19-google-meet-blocked.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet.lst) | [minus-08-20-google-meet-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-20-google-meet-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>08 google-meet + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-21-google-meet-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-21-google-meet-hosters-ip-blocked.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>08 google-meet + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-08-22-google-meet-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/08-google-meet/minus-08-22-google-meet-google.lst) | [minus-08-google-meet-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-08-google-meet-v4.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 08 google-meet | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/08-google-meet.lst) | [08-google-meet.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/08-google-meet.lst) | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>09 tiktok</summary>

<details>
<summary>09 tiktok + 10 hdrezka</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-10-tiktok-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-10-tiktok-hdrezka.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-11-tiktok-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-11-tiktok-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-12-tiktok-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-12-tiktok-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-13-tiktok-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-13-tiktok-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-14-tiktok-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-14-tiktok-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>09 tiktok + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-15-tiktok-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-15-tiktok-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-16-tiktok-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-16-tiktok-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-17-tiktok-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-17-tiktok-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-18-tiktok-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-18-tiktok-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-19-tiktok-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-19-tiktok-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-09-tiktok.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>09 tiktok + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-21-tiktok-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-21-tiktok-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>09 tiktok + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-09-22-tiktok-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/09-tiktok/minus-09-22-tiktok-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 09 tiktok | [09-tiktok.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/09-tiktok.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>10 hdrezka</summary>

<details>
<summary>10 hdrezka + 11 roblox</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-11-hdrezka-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-11-hdrezka-roblox.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-12-hdrezka-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-12-hdrezka-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-13-hdrezka-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-13-hdrezka-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-14-hdrezka-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-14-hdrezka-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>10 hdrezka + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-15-hdrezka-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-15-hdrezka-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-16-hdrezka-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-16-hdrezka-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-17-hdrezka-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-17-hdrezka-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-18-hdrezka-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-18-hdrezka-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-19-hdrezka-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-19-hdrezka-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-10-hdrezka.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>10 hdrezka + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-21-hdrezka-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-21-hdrezka-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>10 hdrezka + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-10-22-hdrezka-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/10-hdrezka/minus-10-22-hdrezka-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 10 hdrezka | [10-hdrezka.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/10-hdrezka.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>11 roblox</summary>

<details>
<summary>11 roblox + 12 openai</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-12-roblox-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-12-roblox-openai.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |

</details>

<details>
<summary>11 roblox + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-13-roblox-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-13-roblox-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>11 roblox + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-14-roblox-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-14-roblox-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>11 roblox + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-15-roblox-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-15-roblox-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>11 roblox + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-16-roblox-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-16-roblox-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>11 roblox + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-17-roblox-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-17-roblox-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>11 roblox + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-18-roblox-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-18-roblox-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>11 roblox + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-19-roblox-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-19-roblox-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>11 roblox + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-11-roblox.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>11 roblox + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-21-roblox-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-21-roblox-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>11 roblox + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-11-22-roblox-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/11-roblox/minus-11-22-roblox-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 11 roblox | [11-roblox.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/11-roblox.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>12 openai</summary>

<details>
<summary>12 openai + 13 claude</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-13-openai-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-13-openai-claude.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |

</details>

<details>
<summary>12 openai + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-14-openai-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-14-openai-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>12 openai + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-15-openai-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-15-openai-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>12 openai + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-16-openai-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-16-openai-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>12 openai + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-17-openai-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-17-openai-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>12 openai + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-18-openai-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-18-openai-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>12 openai + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-19-openai-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-19-openai-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>12 openai + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-12-openai.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>12 openai + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-21-openai-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-21-openai-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>12 openai + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-12-22-openai-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/12-openai/minus-12-22-openai-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 12 openai | [12-openai.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/12-openai.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>13 claude</summary>

<details>
<summary>13 claude + 14 hodca</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-14-claude-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-14-claude-hodca.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |

</details>

<details>
<summary>13 claude + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-15-claude-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-15-claude-ru-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>13 claude + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-16-claude-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-16-claude-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>13 claude + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-17-claude-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-17-claude-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>13 claude + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-18-claude-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-18-claude-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>13 claude + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-19-claude-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-19-claude-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>13 claude + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-13-claude.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>13 claude + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-21-claude-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-21-claude-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>13 claude + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-13-22-claude-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/13-claude/minus-13-22-claude-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 13 claude | [13-claude.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/13-claude.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>14 hodca</summary>

<details>
<summary>14 hodca + 15 ru-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-15-hodca-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-15-hodca-ru-ip-blocked.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |

</details>

<details>
<summary>14 hodca + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-16-hodca-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-16-hodca-news.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>14 hodca + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-17-hodca-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-17-hodca-anime.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>14 hodca + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-18-hodca-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-18-hodca-adult.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>14 hodca + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-19-hodca-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-19-hodca-blocked.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>14 hodca + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca.lst) | [minus-14-20-hodca-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-20-hodca-zscaler-v4.lst) | [minus-14-20-hodca-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-20-hodca-zscaler-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>14 hodca + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-21-hodca-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-21-hodca-hosters-ip-blocked.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>14 hodca + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-14-22-hodca-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/14-hodca/minus-14-22-hodca-google.lst) | [minus-14-hodca-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v4.lst) | [minus-14-hodca-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-14-hodca-v6.lst) |
| 14 hodca | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/14-hodca.lst) | [14-hodca.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/14-hodca.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>15 ru-ip-blocked</summary>

<details>
<summary>15 ru-ip-blocked + 16 news</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-16-ru-ip-blocked-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-16-ru-ip-blocked-news.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |

</details>

<details>
<summary>15 ru-ip-blocked + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-17-ru-ip-blocked-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-17-ru-ip-blocked-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>15 ru-ip-blocked + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-18-ru-ip-blocked-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-18-ru-ip-blocked-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>15 ru-ip-blocked + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-19-ru-ip-blocked-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-19-ru-ip-blocked-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>15 ru-ip-blocked + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-15-ru-ip-blocked.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>15 ru-ip-blocked + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-21-ru-ip-blocked-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-21-ru-ip-blocked-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>15 ru-ip-blocked + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-15-22-ru-ip-blocked-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/15-ru-ip-blocked/minus-15-22-ru-ip-blocked-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 15 ru-ip-blocked | [15-ru-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/15-ru-ip-blocked.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>16 news</summary>

<details>
<summary>16 news + 17 anime</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-17-news-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/16-news/minus-16-17-news-anime.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |

</details>

<details>
<summary>16 news + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-18-news-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/16-news/minus-16-18-news-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>16 news + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-19-news-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/16-news/minus-16-19-news-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>16 news + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-16-news.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>16 news + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-21-news-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/16-news/minus-16-21-news-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>16 news + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-16-22-news-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/16-news/minus-16-22-news-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 16 news | [16-news.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/16-news.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>17 anime</summary>

<details>
<summary>17 anime + 18 adult</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-18-anime-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/17-anime/minus-17-18-anime-adult.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |

</details>

<details>
<summary>17 anime + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-19-anime-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/17-anime/minus-17-19-anime-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>17 anime + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-17-anime.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>17 anime + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-21-anime-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/17-anime/minus-17-21-anime-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>17 anime + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-17-22-anime-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/17-anime/minus-17-22-anime-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 17 anime | [17-anime.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/17-anime.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>18 adult</summary>

<details>
<summary>18 adult + 19 blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-18-19-adult-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/18-adult/minus-18-19-adult-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |

</details>

<details>
<summary>18 adult + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-18-adult.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>18 adult + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-18-21-adult-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/18-adult/minus-18-21-adult-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>18 adult + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-18-22-adult-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/18-adult/minus-18-22-adult-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 18 adult | [18-adult.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/18-adult.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>19 blocked</summary>

<details>
<summary>19 blocked + 20 zscaler</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-19-blocked.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |

</details>

<details>
<summary>19 blocked + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-19-21-blocked-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/19-blocked/minus-19-21-blocked-hosters-ip-blocked.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>19 blocked + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-19-22-blocked-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/19-blocked/minus-19-22-blocked-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 19 blocked | [19-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/19-blocked.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>20 zscaler</summary>

<details>
<summary>20 zscaler + 21 hosters-ip-blocked</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-21-hosters-ip-blocked.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |

</details>

<details>
<summary>20 zscaler + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-22-google.lst) | [minus-20-zscaler-v4.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v4.lst) | [minus-20-zscaler-v6.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus/minus-20-zscaler-v6.lst) |
| 20 zscaler | — | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/20-zscaler.lst) | [20-zscaler.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/20-zscaler.lst) |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

<details>
<summary>21 hosters-ip-blocked</summary>

<details>
<summary>21 hosters-ip-blocked + 22 google</summary>

| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |
| --- | --- | --- | --- |
| main | [minus-21-22-hosters-ip-blocked-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Minus2/21-hosters-ip-blocked/minus-21-22-hosters-ip-blocked-google.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/all.lst) | [all.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/all.lst) |
| 21 hosters-ip-blocked | [21-hosters-ip-blocked.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/21-hosters-ip-blocked.lst) | — | — |
| 22 google | [22-google.lst](https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/22-google.lst) | — | — |

</details>

</details>

</details>

<!-- schemes:end -->

### Вне России, ограничить себе доступ к российскому интернету

Госуслуги, Ozon, РЖД — доступны только из российских IP. Чтобы их добровольно заблокировать, в поле **Remote Domain Lists** указать **russia-outside.lst** (37 доменов):

```url
https://raw.githubusercontent.com/haritos90/allow-domains/main/Russia/russia-outside.lst
```

## Как найти все домены сервиса

Подробная инструкция: [здесь](https://itdog.info/analiziruem-trafik-i-opredelyaem-domeny-kotorye-ispolzuyut-sajty-i-prilozheniya/)

## Как обновлять

`domains.csv` — **единственный файл**, который нужно редактировать: все категории, включая `russia-outside`. Остальные файлы (`.lst`, `-surge.list`, `.srs`, `.json`) генерируются автоматически.

```bash
# Обновить IP-диапазоны (требует интернет, ~30 сек):
python3 get-subnets.py

# После редактирования domains.csv или обновления подсетей:
python3 convert.py all
git add -A
git commit -m "feat: add domains"   # сообщения — по Conventional Commits (feat/fix/chore/docs)
git push
```

## Сравнение списков доменов с upstream

Проект основан на [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains). Последняя проверка — коммит `f1f371b` (2026-11-30): с прошлой проверки в апстриме только обновление подсетей; перенесены пропущенные ранее `consultant.ru` и `magnit.ru` (russia-outside). Чтобы посмотреть, какие домены добавили в апстрим с тех пор:

```bash
# Подключить апстрим как второй источник (один раз):
git remote add upstream https://github.com/itdoginfo/allow-domains.git

# Проверка:
git fetch upstream
git diff f1f371b..upstream/main -- 'Categories/*.lst' 'Services/*.lst' 'Russia/*-raw.lst'
```

Нужные домены из вывода переносятся вручную в `domains.csv`. После переноса обновить хеш `f1f371b` на актуальный (`git rev-parse --short upstream/main`), чтобы следующее сравнение начиналось с новой точки.

## Sing-box / Hiddify

Списки доступны как sing-box rule-set: `.srs` (для клиента) и `.json` (исходник) — рядом с каждым `.lst`, в тех же папках и с теми же именами. Подключаются в секции `route` конфига sing-box, который исполняет Hiddify (отдельного поля под кастомные rule-set в самом приложении нет — правила задаются в конфиге).

Три шага:

1. **Подключить список** — блок в `rule_set` с raw-URL нужного `.srs`; `tag` — любое имя.
2. **Направить трафик** — в `rules` перечислить эти теги и задать `outbound`: `proxy` (через VPN) или `direct` (напрямую).
3. **Остальное** — `final` (напр. `direct`: весь несовпавший трафик идёт напрямую).

`proxy`/`direct` — теги ваших outbound'ов. У сервисов с фиксированными IP к доменному списку подключайте и подсети из `Subnets/IPv4/` и `Subnets/IPv6/`, иначе IP-трафик обойдёт правило.

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "youtube",
        "format": "binary",
        "update_interval": "3d",
        "url": "https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/01-youtube.srs",
        "download_detour": "proxy"
      },
      {
        "type": "remote",
        "tag": "telegram",
        "format": "binary",
        "update_interval": "3d",
        "url": "https://raw.githubusercontent.com/haritos90/allow-domains/main/Categories/04-telegram.srs",
        "download_detour": "proxy"
      },
      {
        "type": "remote",
        "tag": "telegram-v4",
        "format": "binary",
        "update_interval": "3d",
        "url": "https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv4/04-telegram.srs",
        "download_detour": "proxy"
      },
      {
        "type": "remote",
        "tag": "telegram-v6",
        "format": "binary",
        "update_interval": "3d",
        "url": "https://raw.githubusercontent.com/haritos90/allow-domains/main/Subnets/IPv6/04-telegram.srs",
        "download_detour": "proxy"
      }
    ],
    "rules": [
      {
        "rule_set": ["youtube", "telegram", "telegram-v4", "telegram-v6"],
        "outbound": "proxy"
      }
    ],
    "final": "direct"
  }
}
```

- **Всё сразу через прокси** — `Russia/russia-all.srs` (домены) + `Subnets/IPv4/all.srs` и `Subnets/IPv6/all.srs` (подсети) → `proxy`.
- **Наоборот** (весь трафик уже идёт через VPN) — `Russia/russia-outside.srs` → `direct`.

`.srs` — скомпилированный формат, в текстовом редакторе не читается. Чтобы посмотреть содержимое, открой соседний `.json` (это исходник) или выполни `sing-box rule-set decompile file.srs`.

\*Meta признана экстремистской и террористической организацией на территории РФ.
