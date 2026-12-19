# Continuação de Mom — dez segundos em plano-sequência

## Decisões do usuário

Samuel aceitou o resultado enviado em `renders/mom_01/original.mp4` como “bem bom”. Informou saldo de dez créditos, equivalente a dez segundos, e pediu continuação direta do final:

1. O protagonista carrega o Ki e entra num estado mais poderoso.
2. Esse estado permite distinguir Mom verdadeira das ilusões.
3. Ele canaliza o poder para a espada e decapita a verdadeira Mom.
4. Atrai raios do cenário para destruir o restante do corpo.
5. Tudo deve ocorrer em plano-sequência, como continuação do vídeo aceito.

Isso substitui a proposta anterior de encerrar a luta apenas com os dragões do arco. O filme recebido continua intacto; o novo trecho conclui a batalha depois dele. Nenhuma geração foi executada pelo agente e o saldo informado não foi conferido na conta.

## Estado real do final recebido

Arquivo recebido: `hf_20261219_154000_a_b5137458-6e7d-4c42-b1d9-e0155e01f421.mp4`, preservado como `renders/mom_01/original.mp4`.

- 43,458333 s, 848×480, 24 fps, 1.043 quadros.
- Último quadro: índice 1.042 (base zero), em 43,416667 s.
- PNG extraído sem recorte ou redesenho: `renders/mom_01/ultimo_frame.png`.
- Composição final observada: plano geral, guerreiro à esquerda, Mom à direita diante do pavilhão, cedro grande entre eles, chão molhado e luz verde/quente da floresta. Mom continua presente após o ataque dos dragões. Não descrever o final anterior como desaparecimento definitivo da entidade.

## Adição de diálogo — versão atual V02

Samuel acrescentou que Mom percebe que foi encontrada antes de ele falar. Ela diz “O quê!?” em japonês; durante a investida ele anuncia que os genjutsus não funcionam mais e que a encontrou. O corte deve ter força brutal e beleza de composição, sem interromper o plano-sequência.

- **Mom, aproximadamente 2,1–2,5 s:** “なにっ!?” — *Nani!?* — “O quê!?”; surpresa na voz estabelecida, mãos tensas e pequeno recuo da cabeça.
- **Protagonista, aproximadamente 2,7–5,2 s:** “幻術はもう効かない。見つけた。” — *Genjutsu wa mō kikanai. Mitsuketa.* — “O genjutsu não funciona mais. Eu te encontrei.” A tradução e o tempo são a proposta de execução dessa adição.
- A fala dele acompanha o avanço e termina antes do contato da espada. Não sobrepor as vozes. Efeitos ficam abaixo das palavras até o impacto.
- O golpe usa rotação do quadril, arco fino de luz na lâmina, chuva cortada e cabeça separando em silhueta, com reação e recuperação de peso. Preservar a decapitação e a desintegração posterior por raios ambientais.
- Prompt de uso: `MOM_FINAL_10S_PROMPT_V04_START_ONLY.txt`. V01 é histórica sem falas; V02 adicionou as falas; V03 mantém a ação e as vozes, adaptando a entrada ao campo As Start Frame confirmado no menu mostrado pelo usuário. O pacote inclui somente a versão atual.

## Entrada atual: apenas um Start Frame

Samuel confirmou, com captura da interface, que Start Frame e referências adicionais são incompatíveis nessa configuração. **Usar somente o último quadro do vídeo aceito em As Start Frame.** O pacote atual contém apenas `image1.png` para essa entrada. As duas fichas propostas anteriormente continuam preservadas no projeto, mas não são carregadas neste fluxo.

Prompt atual: `MOM_FINAL_10S_PROMPT_V04_START_ONLY.txt`. Não depende de @image1/2/3 ou fichas adicionais. Mantém as duas falas na ordem solicitada, a mesma ação e o mesmo início. Não preencher As End Frame. Seguir `MOM_FINAL_CONFIGURACAO.md`.

A configuração vista já tem 10 s, 480p, Japanese e preço de dez créditos. Tempo ainda aparece como Fast; a recomendação para o plano-sequência é One take, com ação rápida descrita no texto. A seleção final e o preço devem ser conferidos antes da submissão. A entrada correta não garante por si só execução perfeita da câmera e dos movimentos.

## Proposta de encenação

| Tempo | Ação |
| --- | --- |
| 0–2,5 s | Carga de Ki e identificação da Mom real. No fim do bloco, Mom percebe primeiro e diz “なにっ!?”. |
| 2,5–5,5 s | Saca e carrega a katana. Durante a investida diz “幻術はもう効かない。見つけた。” e termina antes de atingir Mom. A câmera acompanha sem corte. |
| 5,5–6,8 s | Um corte à altura do pescoço separa a cabeça em silhueta; contato e perda de apoio legíveis. Sem detalhe gráfico de ferida. |
| 6,8–10 s | Fecha a mão esquerda, atraindo descargas do ambiente para o corpo de Mom. O restante se desfaz em luz e cinza. Câmera assenta no mesmo movimento contínuo. |

Aura, cor e divisão de tempos são propostas desta versão. O estado de Ki intensificado não redesenha o guerreiro nem adiciona armadura, membros ou transformação monstruosa. O último quadro não mostra raios ativos; por isso o prompt introduz filamentos na carga de Ki, preservando a luz inicial, antes de atraí-los no desfecho.

Dez segundos comportam uma sequência muito condensada. Não há validação da execução, continuidade exata, duração ou obediência do modelo. Não consumir geração automaticamente. O usuário executará ou autorizará o envio após conferir o texto e as configurações reais.

## Correção de compatibilidade da entrada

A V04 substitui a V03 para esta configuração: um único quadro inicial, sem fichas de referência. A alteração veio da captura e confirmação de Samuel; não foi uma mudança nas artes. O ZIP atualizado traz apenas esse quadro inicial e a versão atual do prompt.
