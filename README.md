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

## Publicar no GitHub Pages

1. Crie uma organização para a associação no GitHub (gratuita): <https://github.com/organizations/plan>.
2. Dentro dela, crie um repositório público chamado `<organização>.github.io` e envie este código:
   ```sh
   git remote add origin https://github.com/<organização>/<organização>.github.io.git
   git push -u origin main
   ```
3. Em **Settings → Pages**, escolha *Deploy from a branch*, branch `main`, pasta `/ (root)`.
   O site sai em `https://<organização>.github.io` em um ou dois minutos.

### Domínio próprio (opcional)

1. Registre o domínio no [registro.br](https://registro.br) (ex.: `afeve.org.br`; `.org.br` exige o CNPJ da associação).
2. Em **Settings → Pages → Custom domain**, informe o domínio. O GitHub cria um arquivo `CNAME` no repositório.
3. No registro.br, aponte o DNS para o GitHub Pages
   ([instruções](https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site)) e marque **Enforce HTTPS**.

## Pendências

- **Contato:** a página ainda não tem e-mail, Instagram, WhatsApp ou formulário de associação.
- **Prévia de link (WhatsApp, redes):** `og:image` aponta para um caminho relativo. Quando o endereço
  final existir, troque por URL absoluta (ex.: `https://afeve.org.br/marca/afeve-logo-fundo-branco-2048.png`)
  e adicione `<meta property="og:url">`.
