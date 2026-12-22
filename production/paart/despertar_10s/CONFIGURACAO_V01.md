# Hizukiman — despertar e voz familiar, 10 s

Preparado a pedido de Samuel: ele relatou saldo de 10 créditos e quer uma cena de 10 s após o pesadelo de Paart. Mesma estética da animação anterior, japonês, sem novo combate. Preparação de prompt e pacote; nenhuma imagem/vídeo gerado ou crédito gasto pelo agente. Saldo e preço não foram conferidos na conta.

## Interface

Anime Studio; 1990s Retro Cel / Fight / Fear; Fast, 24fps; Japanese; 16:9; 480p; **10s**; **uma variação**. A configuração Fast permanece; a atuação fica fraca e ofegante, sem transformar o desmaio em ação acelerada. Conferir o preço exibido para essa seleção antes de executar.

Todas as três imagens em **As Reference**. **Start Frame e End Frame vazios.** Ordem própria desta cena:

1. `image1.png` — `HIZUKIMAN_ficha_anime90_v1.png`: identidade e membros completos; a máscara da ficha é sobrescrita pela referência 2.
2. `image2.png` — `HIZUKIMAN_mascara_dano_anime90_v1.png`: apenas recorte permanente do dano, não cura nem nova lesão.
3. `image3.png` — `SANTUARIO_anime90_v1.png`: cenário real vazio no acabamento atual.

Não anexar Paart, Sentinela ou o quadro do resultado que mostra a amputação. A silhueta não recebe ficha: sua identidade e aparência permanecem em aberto, sem inventar parentesco biológico, nome, poderes ou uniforme. “Irmão” é a forma de tratamento pedida, não confirmação de laço de sangue.

## Direção proposta

- 0–2 s: cabeça e os DOIS braços completos visíveis; ele abre os olhos, move os dedos e toca o pescoço para perceber que está inteiro.
- 2–6 s: constatação e promessa de vingança, em murmúrio fraco e audível.
- 6–7,5 s: tenta erguer o corpo com as duas mãos; os cotovelos cedem. Continua no chão, sem cura ou novo despertar de poder.
- 7,5–10 s: voz familiar vem do fundo; câmera acompanha o olhar e mostra somente uma silhueta escura, sem rosto. Fala termina e corte seco para preto.

## Falas propostas

| Voz | Japonês | Pronúncia de apoio | Sentido |
| --- | --- | --- | --- |
| Hizukiman, sem força e amargo | 全部幻術か……くそ、絶対に殺してやる。 | Zenbu genjutsu ka… kuso, zettai ni koroshite yaru. | Era tudo genjutsu… merda, eu vou matá-lo. |
| Outra voz masculina, familiar e próxima no tratamento, vinda do fundo | 手を貸そうか、兄弟？ | Te o kasō ka, kyōdai? | Precisa de ajuda, irmão? / Quer uma mão, irmão? |

A primeira frase condensa o pedido em uma fala pronunciável entre 2–6 s; a promessa de matá-lo é motivada pelo que acabou de sofrer. A segunda usa uma oferta natural de ajuda em japonês. As traduções e romanizações são guias, não texto adicional falado no prompt. Nenhum áudio deste trecho foi gerado ou validado.

## Continuidade e montagem

O novo trecho estabelece o estado CORRETO do corpo desde a primeira imagem: cabeça e braços sempre estiveram presentes na realidade; nenhuma regeneração é mostrada. Ferimentos antigos e o recorte da máscara persistem. O quadro anterior com coto não serve como Start Frame, pois reforçaria justamente o erro.

Este clipe novo não modifica automaticamente o vídeo anterior. Para fechar a montagem sem sugerir cura/regeneração, será preciso retirar ou substituir os planos da volta real que ainda mostram o braço amputado, identificados na análise em `production/renders/resultado_20261222_000003/ANALISE.md`. Não houve corte ou remontagem do filme original nesta etapa. O resultado de Paart permanece arquivado integralmente.

Pacote `Hizukiman_Despertar_10s.zip` na raiz. Reconstruir com `python tools/build_hizukiman_wakeup10.py`. Usar apenas `PROMPT_10S_V01.txt` no campo de prompt, com os tokens das três imagens conferidos na interface.
