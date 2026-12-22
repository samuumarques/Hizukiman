# O Falso Santuário

**Etapa atual: [Despertar de Hizukiman — 10 s](production/paart/despertar_10s/PROMPT_10S_V01.txt).** Samuel relatou 10 créditos e pediu continuação: cabeça e ambos os braços presentes desde o primeiro quadro, máscara ainda danificada, promessa de vingança em japonês, tentativa frustrada de levantar e voz familiar oferecendo ajuda; somente silhueta, identidade em aberto. Pacote `Hizukiman_Despertar_10s.zip`, três referências próprias (Hizukiman, dano, santuário), todas As Reference. Configuração e falas em `production/paart/despertar_10s/CONFIGURACAO_V01.md`; build `python tools/build_hizukiman_wakeup10.py`. Nenhuma nova arte, submissão ou edição do filme anterior.

Resultado de Paart recebido: [análise visual](production/renders/resultado_20261222_000003/ANALISE.md). Original preservado, em revisão; não presumir aprovação ou falas validadas.

**Etapa atual: [Paart — prompt V02 de 45 s](production/paart/PROMPT_45S_V02_ANIME_STUDIO.txt).** Design de Paart V01 aprovado. Santuário vazio recriado no anime90 atual, substituindo apenas a quarta referência. Nova arte é proposta; história, tempos, falas e slots1–3 iguais à V01. Instruções em [CONFIGURACAO_45S_V02.md](production/paart/CONFIGURACAO_45S_V02.md). Reconstruir `Paart_AnimeStudio_45s.zip` com `python tools/build_paart_fight45.py`. Arte e versões anteriores preservadas; nenhum vídeo enviado ou crédito gasto pelo agente.

**Entrega atual: [Sentinela V05 — referências com estilo unificado](production/sentinela/REFERENCIAS_V05_ANIME90.md).** Novas fichas de Hizukiman e do Sentinela no mesmo anime90 da abertura, preservando os designs aprovados. São propostas para avaliação; originais intactos. Quatro referências mantidas, trocando apenas 1/2. `PROMPT_45S_V05_ANIME_STUDIO.txt` é idêntico à V04: mesma luta e falas. Instruções em `CONFIGURACAO_V05_ANIME_STUDIO.md`, dentro de `production/sentinela/`. Reconstruir `Sentinela_AnimeStudio_45s.zip` com `python tools/build_sentinel_fight45.py`. Nenhuma geração de vídeo enviada pelo agente.

**Direção do capítulo dos guardiões: `production/CORRECAO_V05.md`.** O pacote V04 é histórico e precisa de revisão antes de nova tentativa. A direção atual exige os sete guardiões mortos antes da subida a Mom, com espada e Raikiri, além dos anúncios “Katon: Goukakyuu no Jutsu!” e “Raikiri!”. **As dez imagens permanecem as mesmas.** O prompt V05 mantém o desenho 2D com estética de anime dos anos 90, traço e acabamento modernos, melhorando atuação, movimento e câmera.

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

## Histórico — continuação de Mom em dez segundos

A versão anterior **V07_FAST_REFERENCES**: Samuel rejeitou a tentativa por ficar em um plano e escolheu três referências. Usar `production/MOM_FINAL_10S_PROMPT_V07_FAST_REFERENCES.txt` com a batalha, o guerreiro com capa e Mom revelada, todas em As Reference, Start/End Frame vazios. **Fast**, 24fps quando disponível, Japanese, 480p e 10s; sete planos propostos com cortes e continuidade física. Ler `production/MOM_FINAL_CONFIGURACAO.md`. A exigência anterior de plano-sequência está superada.

O vídeo recebido está em `production/renders/mom_final_tentativa_01/`, com original, metadados, SHA-256, amostras e análise. Recebido: 9,75 s, 848×480, 24fps. Não aprovado pelo usuário. As versões anteriores e todas as artes continuam preservadas. Nenhuma nova geração foi submetida pelo agente; saldo atual não conferido.

Reconstruir `Mom_Final_10s.zip` com `python tools/build_mom_final10.py`. O pacote atual contém as três imagens originais verificadas, prompt V07 e instruções.
