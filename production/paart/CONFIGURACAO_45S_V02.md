# Paart — configuração e ordem V02

Prompt de colar: `PROMPT_45S_V02_ANIME_STUDIO.txt`. Preparado a pedido de Samuel após aprovação expressa de Paart V01. São 45 s, múltiplos planos motivados, no estilo atual. Nenhum vídeo foi enviado ou crédito gasto pelo agente.

A V02 substitui apenas image4 e sua descrição no prompt. História, tempos e falas da V01 são iguais; artes e documentos anteriores permanecem arquivados. Detalhes em `SANTUARIO_ANIME90_V01.md`.

## Configuração

Anime Studio; 1990s Retro Cel; Fight; Fear; Fast; 24fps; Japanese; 16:9; 480p; 45s; uma variação. Não usar One take. Verificar duração e preço efetivamente exibidos pela interface; não presumir geração gratuita ou saldo disponível.

## Anexar nesta ordem

Todas em **As Reference**. Deixar **As Start Frame** e **As End Frame** vazios. Conferir os tokens reais na interface antes de colar o texto: o prompt usa exatamente estes quatro números.

| Slot | Arquivo no ZIP | Origem e função |
| --- | --- | --- |
| @image1 | image1.png | `HIZUKIMAN_ficha_anime90_v1.png`: identidade, anatomia, traje e estilo. A máscara intacta desta ficha é sobrescrita por image3 desde o início; o arco não fica na mão. |
| @image2 | image2.png | `PAART_ficha_anime90_v1.png`: design aprovado, rosto de carne dobrada, sobretudo, faixa e katana. As vistas mostram um único demônio. |
| @image3 | image3.png | `HIZUKIMAN_mascara_dano_anime90_v1.png`: apenas a geometria do dano já existente, canto inferior esquerdo anatômico e presa esquerda lascada. Persistente durante todo o filme. |
| @image4 | image4.png | `SANTUARIO_anime90_v1.png`: nova arte vazia do santuário no anime90 atual. Patamar, pavilhão, chuva, paleta e acabamento; não contém personagens. Proposta criada a pedido de Samuel, ainda sem aprovação individual. |

Não usar a ficha de Mom nem a do Sentinela neste capítulo. Ambos permanecem mortos; a semelhança de Paart com Mom está no próprio design aprovado. As quatro imagens são cópias exatas dos originais arquivados.

## Direção e limites desta preparação

O prompt tem 4.414 caracteres e 4.546 bytes UTF-8, abaixo do ponto em que um prompt anterior foi truncado perto de 5.000. Conferir que a última frase foi colada inteira: `Reality injuries persist; nightmare mutilations stay illusory.` A checagem de tamanho reduz o risco; não constitui leitura de um limite oficial da plataforma.

Abre com Hizukiman inconsciente e piscando. Paart domina combate físico e jogos mentais no pesadelo, frustra Chidori Ônix, corta o braço direito, abre o sétimo portão, espanca e decapita. Afastamento do olho revela que tudo ocorreu no genjutsu; desafio final ocupa os oito segundos finais. Tempos, escolha do braço direito, coreografia e redação japonesa são propostas de execução do enredo solicitado, não mudanças no design aprovado.

Hizukiman começa e termina no mundo real com cabeça e dois braços presentes, ferimentos do Sentinela e a mesma máscara quebrada. A perda de membros pertence apenas ao genjutsu; não mostrar regeneração. Paart recupera a espada que largou antes do corte final. A surpresa permanece sem revelar conteúdo.

Não há novo vídeo final do Sentinela recebido nesta etapa. A abertura proposta continua a situação narrativa conhecida, sem afirmar emenda exata de enquadramento ou áudio. Como são referências, não há garantia de primeiro quadro idêntico. Conferir visualmente o resultado antes de chamar a continuidade de aprovada.

Reconstruir o ZIP com `python tools/build_paart_fight45.py`. Pacote: `Paart_AnimeStudio_45s.zip`, na raiz do repositório. A versão do Sentinela continua preservada.
