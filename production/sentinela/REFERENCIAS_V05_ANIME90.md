# V05 — fichas dos dois personagens no mesmo estilo de anime

## Pedido

Samuel sugeriu adaptar a arte dos personagens ao estilo da nova abertura e do detalhe de máscara, dizendo “ficou perfeito inclusive”. Isso firma a direção estética e autoriza a adaptação. Foram adaptadas as fichas dos **dois personagens desta próxima luta: Hizukiman e Sentinela**. A identidade aprovada de cada um permanece a base; as novas fichas são entregas para avaliação, sem presumir aprovação individual dos PNGs recém-gerados.

O prompt de envio **PROMPT_45S_V05_ANIME_STUDIO.txt é byte a byte idêntico à V04**. Não houve alteração de história, tempos, falas, sangue ou dano. A versão marca a troca das referências 1 e 2; os quatro slots continuam os mesmos.

## Fichas adaptadas

### Hizukiman — image1

Arquivo `../assets/HIZUKIMAN_ficha_anime90_v1.png`. Origem gerada: `/workspace/generated_images/exec-2852d4b2-8003-411f-bee7-4c87ec98177f.png`. Prompt: `../generation_sources/HIZUKIMAN_FICHA_ANIME90_V01_PROMPT.txt`.

Usou a ficha original com capa para desenho/construção e a nova abertura `POS_MOM_anime90_v2.png` para traço e tratamento. Contornos mais limpos, sombras de cel em massas e tons carvão/violeta, vermelho gasto e bronze; fundo liso azul-cinza.

Preservados os elementos principais: máscara Oni e presas inicialmente inteiras, chifre direito quebrado, esquerdo intacto, mecha branca/rabo preto, braço direito tatuado, esquerdo com armadura, capa rasgada, lenço/faixa vermelha, arco na mão esquerda na ficha, katana embainhada no quadril esquerdo e aljava. As várias vistas são um personagem; não viram um grupo no vídeo. A máscara quebrada continua sendo estado posterior definido exclusivamente pela referência 4.

### Sentinela — image2

Arquivo `../assets/SENTINELA_ficha_anime90_v1.png`. Origem gerada: `/workspace/generated_images/exec-ea2a87da-1fde-4aec-85b3-f85acd0957d4.png`. Prompt: `../generation_sources/SENTINELA_FICHA_ANIME90_V01_PROMPT.txt`.

Usou o design aprovado para construção e a nova ficha de Hizukiman para compartilhar traço, sombras, paleta e fundo. Mantidos massa colossal, elmo fechado, dois braços, placas grandes, cordas/papéis e junção sob o braço direito envolvendo costelas até costas. Couraça começa fechada e intacta; não expor o ponto antes da flecha e do corte.

O fundo e o acabamento mudaram, sem proposta de arma, chifre, face ou membro novo. A ficha antiga aprovada segue preservada como design canônico de origem.

## Quatro referências atuais

| Slot | Arquivo no ZIP | Função |
| --- | --- | --- |
| @image1 | image1.png | Nova ficha de Hizukiman, identidade inicial no traço atual. |
| @image2 | image2.png | Nova ficha do Sentinela, mesma armadura no traço atual. |
| @image3 | image3.png | Abertura pós-Mom em anime90, máscara facial intacta. |
| @image4 | image4.png | Detalhe da máscara danificada, só após o primeiro soco. |

Não carregar as fichas antigas junto dessas por engano: substituir os anexos do teste anterior pelas quatro imagens do pacote atual, conferir os tokens e manter tudo como As Reference. A imagem 4 não define pose, cenário ou olhos do Ultra Instinto; apenas a geometria do dano. A primeira imagem permanece sem sangue e sem o painel faltando.

## Arquivamento e limites

Cada nova imagem foi copiada byte a byte e verificada pelo utilitário de inventário, com dimensões e SHA-256. Fontes originais, versões anteriores e estados de dano não foram sobrescritos. Arquivamento local e Git/remoto são verificados separadamente antes de relatar backup.

Uniformizar o desenho dá referências mais coerentes ao modelo; não garante por si só consistência de animação, anatomia ou dano ao longo do filme. Nenhuma geração de vídeo foi executada pelo agente. Configuração permanece Anime Studio / 1990s Retro Cel, Fight, Fear / Fast, 24fps / Japanese / 45s / 16:9 / 480p, conforme captura anterior que mostrava 45 créditos; saldo atual não foi consultado.
