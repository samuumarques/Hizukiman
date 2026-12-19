# Primeira tentativa — análise do arquivo recebido

## Preservação e alcance

Original: `original.mp4`, preservado byte a byte e versionado. Nome recebido e SHA-256 em `manifest.json`. Metadados em `metadata.json`; quadros de análise e verificações em `analise/`. Não foram aplicados cortes, correções, reencodificação ou extensão ao arquivo original.

A avaliação visual usa amostras de todo o vídeo a cada segundo, amostras da abertura a cada 0,5 s, trecho do raio a cada 0,25 s e quadros de detalhe. Isso permite identificar os erros descritos abaixo, mas não substitui uma avaliação auditiva nem garante todos os detalhes de movimento entre as amostras. A faixa de áudio foi preservada e decodificada, mas não escutada nem transcrita nesta sessão. Não afirmar que as quatro falas foram executadas corretamente. Samuel informou que também considera as falas problemáticas.

O texto efetivamente colado e as associações de referências usadas no Higgsfield não foram conferidos. A comparação é com a V04 preparada no repositório, não com uma prova dos parâmetros da submissão.

## Resultado técnico

- Vídeo H.264, **848 × 480**, **24 fps**, **1.067 quadros**, duração **44,458333 s**.
- Áudio AAC estéreo, 44.100 Hz, duração aproximada 44,441655 s.
- Decodificação completa de vídeo e áudio concluída sem erro de mídia.
- A meta de 45 s a 24 fps exigiria 1.080 quadros; faltam 13 quadros no arquivo recebido.
- O preto final existe: começa aproximadamente em **44,041667 s**, ocupa os últimos dez quadros e dura **0,416667 s**. Não corresponde ao intervalo proposto 44,5–45 s. Não dizer que não há tela preta.
- A origem da diferença de duração não foi estabelecida. Não atribuir a encurtamento de prompt, exportação ou modelo sem evidência.

## O que a primeira tentativa conseguiu

A estrutura ampla foi seguida: aproximação sob chuva, menina e moradores, poça, fogo, luta, raio, subida e Mom. A máscara, capa, tatuagem e equipamentos mantêm reconhecimento geral do protagonista. Há esforço de cerco, agarrão, rasgo de capa, dois adversários caindo e sobreviventes perseguindo. A forma atual de Mom aparece no final sem o antigo olho âmbar. O resultado não é simplesmente uma montagem literal das pranchas.

## Falhas observadas

| Tempo aproximado | Evidência | Consequência |
| --- | --- | --- |
| 4–7 s | Alguns moradores já apresentam proporções alongadas ou postura da forma demoníaca antes da descoberta. | A distinção humano/disfarce/corpo real fica enfraquecida. |
| 9–10 s | A mão acima da água já tem dedos longos e garras; o reflexo repete uma mão semelhante. Ver `analise/reflexo_09_5.png`. | Não se realiza o contraste central pedido: mão humana acima, garra revelada só na água. |
| 12–28 s | Parte do bando sustenta posições de fundo enquanto poucos atacam; entre cortes aparecem mudanças grandes de pose e proporção. | Há ameaça coletiva, mas falta uma coreografia sustentada com trajetórias, apoios e contatos claros. Não basta multiplicar membros ou cortar rápido. |
| 18–20 s | O fogo passa diante dos adversários e os faz reagir. | A função de afastamento aparece melhor que a função letal do raio; pode ser aproveitada, embora ainda precise de encenação consistente. |
| 28,5–32,75 s | Preparação com dedos que mudam de disposição, palma aberta e descarga elétrica contra adversários, sem a leitura inequívoca de duas estocadas perfurantes com corpo e mão comprometidos no contato. Ver `analise/raio_detalhe.jpg`. | O golpe parece descarga/choque de palma, em vez da ação corporal do Raikiri pretendida. Dois inimigos caem; não afirmar ausência absoluta de efeito, mas as mortes e os contatos não ficam tão claros quanto solicitado. |
| 31–32 s | O carregador aparece ereto, com configuração próxima de um humano alongado em vez da postura invertida aprovada. | A identidade do segundo alvo e a continuidade de sua anatomia se perdem. |
| 39 s | Mom apresenta **oito braços**: três pares laterais e o par central em oração. Ver `analise/mom_39.png`. | Diverge dos seis braços aprovados, apesar da referência correta. |
| 0–44,46 s | Arquivo em 480p e alterações de proporções entre planos. | A nitidez e a estabilidade do acabamento ficam abaixo das artes-base. Não confundir aumento de resolução com correção automática da coreografia ou do desenho. |

## Falas e estilo: limites da conclusão

Samuel apontou golpes, movimentação, visual/estilo, continuidade e falas como problemas. A revisão precisa cobrir o conjunto. Não há verificação de idioma, texto, interpretação vocal, timbre ou sincronia auditiva nesta análise. A existência de uma faixa AAC não prova execução das falas.

Não foi feita comparação lado a lado com um arquivo do filme ITOKIRI. Portanto, esta análise não atribui uma diferença estilística exata a ele. O nível desejado de atuação, peso e acabamento continua sendo uma meta, não algo garantido por citar o nome de uma referência.

## Causas possíveis — hipóteses, não fatos estabelecidos

- As pranchas com humanos e demônios juntos podem ter favorecido mistura de estados. O próprio resultado mostra essa mistura; não se provou qual entrada a causou.
- O quadro de raio é uma pose de preparação. Ele não mostra avanço, contato letal e queda; o texto sozinho não foi suficiente para produzir esses três estados com clareza nesta tentativa.
- Dezoito planos, sete guardiões com duas formas, reflexos seletivos, quatro falas, transições de equipamento e duas mortes em uma geração exigem muitas continuidades simultâneas.
- A densidade do pedido e as limitações da geração podem contribuir. Não alegar que houve corte automático de prompt, erro de upload ou falha de algum parâmetro sem ver a submissão real.

## Correção proposta antes de uma nova geração

1. **Rever a estratégia de referências**, sem redesenhar silenciosamente personagens aprovados: tornar inequívoco qual estado humano ou demoníaco pertence a cada momento. Avaliar separar os estados nas imagens, em vez de apenas repetir restrições no texto.
2. **Definir a ação do Raikiri por estados legíveis:** mão alinhada em ponta, corpo avança apoiado, mão alcança o alvo, reação e queda, recuperação do apoio. Cada vítima é identificada pela mesma roupa e anatomia antes e depois. Evitar uma palma parada disparando eletricidade.
3. **Simplificar tarefas simultâneas por plano.** Preservar os três encurralamentos e a luta difícil, mas fixar quem pressiona, quem segura e onde está a saída em cada batida; os demais mantêm o cerco, sem mudança arbitrária de posição.
4. **Proteger o suspense da poça:** humano acima e reflexo demoníaco como comparação clara. Não revelar garras antes dessa informação.
5. **Controlar Mom:** seis braços, com vistas de enquadramento que facilitem manter dois pares laterais e um central. Não resolver um erro de contagem adicionando mais descrição contraditória à mesma prancha.
6. **Reavaliar falas e som antes do próximo envio.** Considerar vozes e mixagem separadas da geração visual, como proposta de produção. Não substituir a análise auditiva por suposições.
7. **Confirmar qualidade e parâmetros reais.** 1080p, se elegível à gratuidade, ajuda nitidez; não garante estilo, movimento ou obediência. Guardar captura dos parâmetros e texto efetivamente enviado.

Não consumir outra tentativa agora. Não há V05 autorizada para execução. O primeiro vídeo permanece como teste arquivado, sem ser marcado como resultado final aprovado.
