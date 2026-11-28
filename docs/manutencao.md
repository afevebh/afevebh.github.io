# Manutenção do site

O site é um único `index.html`, com o CSS embutido, sem etapa de build e sem dependências. As fontes
(Young Serif nos títulos e Figtree no texto) são carregadas do Google Fonts.

## Editar e ver localmente

Edite o `index.html` e abra no navegador, ou sirva a pasta:

```sh
python3 -m http.server 8000   # http://localhost:8000
```

## Testar em vários tamanhos de tela

A abertura da página (o hero) precisa ocupar a tela inteira sem transbordar. O teste abre o site no
Google Chrome, com emulação de celular, em 13 tamanhos (de monitor de 1920px a celular de 320px,
incluindo celular deitado). Ele mede o hero, procura rolagem lateral e sai com erro se algum tamanho
falhar.

```sh
uv run --no-project --with playwright python ferramentas/testar_responsivo.py index.html ferramentas/prints
```

Os prints ficam em `ferramentas/prints/`, pasta que o git ignora.

## Publicar

O GitHub Pages publica a branch `main` a partir da raiz do repositório. Para publicar, basta enviar
as alterações:

```sh
git push
```

O arquivo `.nojekyll` faz o GitHub Pages servir os arquivos como estão, sem processá-los.

## Domínio

O site responde em **afeve.org**. O domínio está no DNS da HostGator, verificado na organização
`afevebh` (*Settings → Pages* da organização) e configurado no repositório (*Settings → Pages →
Custom domain*, que também grava o arquivo `CNAME` na raiz).

Registros de DNS, conforme a
[documentação do GitHub](https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site):

| Tipo | Nome | Valor |
|---|---|---|
| A | `afeve.org` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| AAAA | `afeve.org` | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |
| CNAME | `www` | `afevebh.github.io.` |
| TXT | `_github-pages-challenge-afevebh` | valor indicado pelo GitHub na verificação (não apague) |

Não crie registros curinga (`*.afeve.org`): a documentação do GitHub alerta que eles abrem risco de
alguém sequestrar subdomínios.

Se o domínio mudar, troque `https://afeve.org` no `index.html` em `og:url`, `og:image` e
`canonical`. Essas tags montam a prévia do link no WhatsApp e nas redes.

## Regerar o logo

O logo foi redesenhado em vetor por um script, que converte os textos em curvas a partir da fonte
Montserrat:

```sh
mkdir -p ferramentas/fontes
curl -sSLo ferramentas/fontes/Montserrat.ttf "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
uv run --no-project --with fonttools python ferramentas/gerar_logo.py ferramentas/fontes/Montserrat.ttf ferramentas/saida
```

Os SVGs saem em `ferramentas/saida/`. Confira e copie para `marca/`. Para gerar os PNGs:

```sh
uv run --no-project --with cairosvg python -c "
import cairosvg
cairosvg.svg2png(url='marca/afeve-logo.svg', write_to='marca/afeve-logo-2048.png', output_width=2048)
"
```
