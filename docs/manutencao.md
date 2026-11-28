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

## Domínio próprio

1. **Verifique o domínio na organização**, para que ninguém mais possa usá-lo no GitHub Pages: em
   *Settings → Pages* da organização, clique em *Add a domain* e crie no DNS o registro TXT que o
   GitHub indicar.
2. **Aponte o DNS para o GitHub Pages.** No registro.br, em *DNS → Editar zona*:

   | Tipo | Nome | Valor |
   |---|---|---|
   | A | *(vazio)* | `185.199.108.153` |
   | A | *(vazio)* | `185.199.109.153` |
   | A | *(vazio)* | `185.199.110.153` |
   | A | *(vazio)* | `185.199.111.153` |
   | CNAME | `www` | `afevebh.github.io.` |

3. **Informe o domínio no repositório**, em *Settings → Pages → Custom domain*. Quando o certificado
   sair, marque *Enforce HTTPS*.
4. **Atualize o endereço no `index.html`**: troque `https://afevebh.github.io` pelo novo domínio em
   `og:url`, `og:image` e `canonical`. Essas tags montam a prévia do link no WhatsApp e nas redes.

Referência: [documentação do GitHub sobre domínios no Pages](https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site).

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
