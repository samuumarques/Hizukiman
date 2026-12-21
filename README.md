# O Falso Santuário

**Direção em vigor: `production/CORRECAO_V05.md`.** O pacote V04 é histórico e precisa de revisão antes de nova tentativa. A direção atual exige os sete guardiões mortos antes da subida a Mom, com espada e Raikiri, além dos anúncios “Katon: Goukakyuu no Jutsu!” e “Raikiri!”. **As dez imagens permanecem as mesmas.** O prompt V05 mantém o desenho 2D com estética de anime dos anos 90, traço e acabamento modernos, melhorando atuação, movimento e câmera.

Curta de terror folclórico japonês de 45 segundos, dirigido por Samuel Marques. Preparação visual para animação no Higgsfield com Kling como modelo pretendido.

- `production/DIRECAO_ATUAL.md`: decisões, aprovações e plano narrativo.
- `production/assets/`: arquivos de imagens arquivados, incluindo histórico em subpasta.
- `production/originais_transferidos/`: pacote inicial preservado como histórico.
- `production/ACERVO_VERIFICADO.json`: arquivos realmente disponíveis, dimensões, integridade e pendências.
- `production/ENCENACAO_V03.md`: proposta de coreografia e continuidade.
- `production/QUADROS_COMBATE.md`: composição dos quadros ainda não gerados.
- `AGENTS.md`: instrução permanente de arquivamento e commits para cada entrega.

As nove imagens de `projetohizuman.zip` estão arquivadas integralmente em `production/assets/`, com nomes descritivos. O ZIP original está em `production/recebidos/projetohizuman.zip`. A correspondência de cada nome original para seu destino e SHA-256 consta no inventário. As quatro pendências anteriores foram resolvidas.

O acervo atual contém onze imagens aprovadas para referência, incluindo os dois quadros de combate v1, uma versão anterior de Mom preservada como histórico e dez imagens do pacote inicial. Nenhuma imagem recebida no ZIP ficou pendente.

Para verificar o acervo: `python tools/archive_image.py --refresh` (requer Pillow, disponível no ambiente atual).

Para arquivar um novo arquivo, sem alterar seus bytes:

```sh
python tools/archive_image.py CAMINHO_ORIGEM NOME_DESCRITIVO.png --status proposta
```

Em seguida conferir e registrar os novos arquivos em commit. A exibição no chat não confirma arquivamento. Commit local e envio ao GitHub são etapas distintas: verificar ambos antes de relatar backup remoto.

## Preparação para Higgsfield — V04

`production/higgsfield_v04/` contém as dez referências numeradas, prompt integral, manifesto e decupagem proposta de 45 segundos. Ler `production/REVISAO_V04.md`: número e identidades dos mortos, divisão dos slots e falas ainda são propostas para revisão. Nenhuma geração de vídeo foi executada.

Para reconstruir e verificar o ZIP de entrega: `python tools/build_higgsfield_package.py`. Ele produz `Arquivo_Santuario.zip` a partir dos arquivos versionados; o ZIP gerado fica fora do Git para evitar duplicação dos mesmos dados. As dez imagens e os documentos do pacote estão versionados.

## Primeiro resultado recebido

O vídeo original da primeira tentativa enviada por Samuel está em `production/renders/tentativa_01/original.mp4`, com metadados, SHA-256, amostras visuais e relatório `ANALISE.md`. Resultado ainda não aprovado: requer revisão de combate, anatomia/continuidade, estilo e falas. Duração real 44,458333 s, 848×480, 24 fps. A análise auditiva das falas permanece não realizada; não há validação de idioma ou interpretação vocal.

## Prompt V05 — mesmas dez imagens

Usar `production/KLING_45S_PROMPT_V05.txt` e revisar `production/REVISAO_V05_PROMPT.md`. Nenhuma imagem foi alterada. As dez referências continuam em `production/higgsfield_v04/image1.png` a `image10.png`; conservar essa ordem. O arquivo de prompt antigo V04 permanece como histórico.

## Luta contra Mom — Anime Studio

Direção atual em `production/LUTA_MOM.md`. Seleção de seis imagens existentes em `production/MOM_REFERENCIAS_MANIFEST.json`; prompt compacto de 45 s proposto em `production/MOM_45S_PROMPT_COMPACTO_V02.txt` (4.029 caracteres). O rascunho longo anterior fica como histórico após truncamento relatado no campo. Fast é escolha do usuário. Para reconstruir o ZIP de referências: `python tools/build_mom_package.py`. Não confundir essa ordem própria com os dez slots da história dos guardiões. Não houve execução ou autorização de gasto.

## Continuação de Mom — dez segundos

Direção atual V06: nova imagem proposta `production/assets/MOM_FINAL_06_confronto_inicio_v1.png`, com os dois já em confronto. Prompt `production/MOM_FINAL_10S_PROMPT_V06_COMBATE.txt`: luta difícil, abertura na defesa, raio concentrado na espada e decapitação apenas perto do fim. Ler `production/MOM_FINAL_CONFIGURACAO.md`; One take, 24fps, Japanese, 480p, 10s, custo mostrado dez créditos. A imagem aproxima a cena e não é o último quadro exato do filme anterior. Nenhum vídeo foi submetido pelo agente.

Original aceito em `production/renders/mom_01/original.mp4`, último quadro preservado e versões anteriores intactas. Reconstruir o ZIP de entrega com `python tools/build_mom_final10.py`; o pacote atual contém a nova imagem como Start Frame, prompt atual e instruções. Imagem nova aguarda avaliação de Samuel.
