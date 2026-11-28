# AFEVE — site institucional

Landing page da **AFEVE, Associação de Famílias da EMEI Vila Estrela** (Belo Horizonte, MG).
Site estático: um `index.html` com CSS embutido, sem build e sem dependências, pronto para o GitHub Pages.

O conteúdo vem do objeto social do estatuto da associação (arts. 1º a 5º). O site não publica dados
pessoais de associados ou da diretoria.

## Estrutura

```
index.html          página única (HTML + CSS)
marca/              logo e símbolo (SVG vetorial + PNG 2048px)
ferramentas/        scripts de manutenção (não fazem parte do site)
  gerar_logo.py       redesenha o logo em SVG a partir da fonte Montserrat
  testar_responsivo.py  mede o hero em 13 tamanhos de tela e tira prints
.nojekyll           faz o GitHub Pages servir os arquivos como estão
```

### Arquivos da marca

| Arquivo | Uso |
|---|---|
| `afeve-logo.svg` | Logo completo, fundo transparente |
| `afeve-logo-fundo-escuro.svg` | Logo sobre fundo preto |
| `afeve-simbolo.svg` | Só o símbolo (favicon, avatar, redes sociais) |
| `*-2048.png`, `afeve-simbolo-1024.png` | Versões em PNG para quem não usa SVG |

Cores: marrom `#6b3f17`, âmbar `#b57a1e`, dourado `#e8a80f`. Fontes do site: Young Serif (títulos)
e Figtree (texto), carregadas do Google Fonts.

## Ver localmente

Abra o `index.html` no navegador, ou sirva a pasta:

```sh
python3 -m http.server 8000   # http://localhost:8000
```

## Testar a responsividade

O hero precisa ocupar a tela inteira sem transbordar em nenhum tamanho. O teste abre a página no
Chrome com emulação de celular em 13 tamanhos (de 1920px a 320px, incluindo celular deitado), mede o
hero e procura rolagem lateral. Sai com erro se algum tamanho falhar.

```sh
uv run --no-project --with playwright python ferramentas/testar_responsivo.py index.html ferramentas/prints
```

Usa o Google Chrome instalado na máquina. Os prints ficam em `ferramentas/prints/` (ignorada pelo git).

## Publicação

O site está no ar em **<https://afevebh.github.io>**, publicado pelo GitHub Pages a partir da branch
`main` (pasta raiz) do repositório [`afevebh/afevebh.github.io`](https://github.com/afevebh/afevebh.github.io).
Todo push na `main` republica o site em um ou dois minutos.

### Domínio próprio (opcional)

1. Registre o domínio no [registro.br](https://registro.br) (ex.: `afeve.org.br`; `.org.br` exige o CNPJ da associação).
2. Em **Settings → Pages → Custom domain**, informe o domínio. O GitHub cria um arquivo `CNAME` no repositório.
3. No registro.br, aponte o DNS para o GitHub Pages
   ([instruções](https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site)) e marque **Enforce HTTPS**.

## Pendências

- **Contato:** a página ainda não tem e-mail, Instagram, WhatsApp ou formulário de associação.
- **Domínio próprio:** se a associação registrar um domínio, troque `https://afevebh.github.io` pelo
  novo endereço em `og:url`, `og:image` e `canonical` no `index.html`.
