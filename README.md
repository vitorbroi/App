<p align="center"><img src="assets/logo.png" width="220" alt="Onda Launcher"></p>

<h1 align="center">Onda Launcher</h1>

Launcher Android minimalista em lista, no estilo do Niagara. Código próprio, **sem bibliotecas externas** (só o SDK do Android). Pacote `br.onda.launcher`, minSdk 26.

## Baixar e testar

<!-- APKS:INICIO -->
### [📲 Baixar o APK mais recente: versão 4.0](apk/OndaLauncher-4.0.apk?raw=true)

Toque no link, baixe e abra o arquivo para instalar. O Android vai pedir para permitir instalar de fontes desconhecidas.

| Versão | APK (toque para baixar) | Tamanho | Código-fonte |
|:--|:--|:--|:--|
| **4.0** | [📲 OndaLauncher-4.0.apk](apk/OndaLauncher-4.0.apk?raw=true) | 0.2 MB | [zip](fontes/OndaLauncher-4.0-fonte.zip) |
| **3.9** | — | — | [zip](fontes/OndaLauncher-3.9-fonte.zip) |
| **3.8** | — | — | [zip](fontes/OndaLauncher-3.8-fonte.zip) |
| **3.7** | — | — | [zip](fontes/OndaLauncher-3.7-fonte.zip) |
<!-- APKS:FIM -->

**Como instalar:** baixe o APK pelo celular, toque no arquivo e permita instalar de fontes desconhecidas. Depois abra o Onda e defina como launcher padrão.
Achou um erro ou tem ideia? Abra uma [issue](../../issues) com o modelo do celular e a versão do Android.

> São APKs de **debug**, para teste. Para atualizar por cima de uma versão anterior, use sempre os APKs deste repositório (a assinatura é a mesma). Se vier de outra origem, desinstale antes.

## Novidades da 4.0
Relógio em 10 formatos e bateria em 10 formatos, com cor, tamanho, espessura e fundo ajustáveis. Veja o [CHANGELOG](CHANGELOG.md).

## Uso de IA (transparência)
Este app foi **desenvolvido com ajuda de inteligência artificial**: o código das versões foi escrito pelo Claude (Anthropic) a partir das ideias e pedidos do autor, que direciona o projeto, instala e testa no celular.
Isso significa que pode haver bugs que ninguém revisou linha por linha. Revise o código antes de confiar nele e leia as permissões abaixo. Contribuições e correções são bem-vindas.

## Permissões especiais
- Acesso a notificações: selos, texto sob o favorito e widget de mídia
- Acessibilidade: só para o toque duplo bloquear a tela
- Acesso ao uso de apps: limites diários e tempo de tela
- Agenda e Contatos: opcionais

Nada é enviado para a internet: o app não pede permissão de rede.

## Como o repositório é organizado
```
apk/        um APK por versão: OndaLauncher-4.0.apk, ...   (gerado pela Action)
fontes/     um zip por versão: OndaLauncher-4.0-fonte.zip, ...
assets/     logo
scripts/    atualizar_readme.py (monta a tabela de downloads)
.github/workflows/   build.yml (gera o APK) e indice.yml (atualiza a tabela)
CHANGELOG.md
```
**Para lançar uma versão nova:**
1. Coloque o zip em `fontes/` com o nome `OndaLauncher-X.Y-fonte.zip` e faça o commit.
2. A Action pega o zip de **maior versão** (4.10 vem depois de 4.9), compila, guarda o APK em `apk/`, atualiza a tabela acima e publica também em [Releases](../../releases) com a tag `vX.Y`.

Lembre de subir `versionCode` e `versionName` em `app/build.gradle` dentro do zip.
Quer deixar um APK antigo disponível? Coloque em `apk/` com o nome `OndaLauncher-X.Y.apk`; a tabela se atualiza sozinha.

## Compilar localmente
Extraia o zip mais recente de `fontes/`, abra a pasta `OndaLauncher3` no Android Studio e use Build > Build APK(s).

## Chave de assinatura
O zip inclui `debug.keystore` (senha padrão `android`) só para manter a mesma assinatura entre versões de teste. **Não use essa chave para nada sério**: qualquer pessoa pode assinar um APK com ela.

## Autor e contato
- **Vitor Oliveira Neves**: criador do projeto, direção, testes e publicação.
- **Claude (Anthropic)**: assistente de IA que escreveu o código a partir dos pedidos do autor.

Dúvidas, sugestões ou parcerias: [vitorolivera2005@gmail.com](mailto:vitorolivera2005@gmail.com).
Para bugs e ideias, prefira abrir uma [issue](../../issues), assim todo mundo acompanha.

## Créditos
Ícones: Material Design Icons (Google), licença Apache 2.0.

## Licença
[MIT](LICENSE) © 2026 Vitor Oliveira Neves. Você pode usar, copiar, modificar e distribuir, mantendo o aviso de copyright e a licença.
