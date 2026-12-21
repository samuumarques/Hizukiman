# Continuação de Mom — V07, três referências e montagem Fast

**Histórico V07 de dez segundos. O fluxo atual é `mom_kling_45s_final/CONFIGURACAO.md`, com uma cena completa de 45 s no Kling.**

Samuel rejeitou o enquadramento único do vídeo recebido e escolheu três referências. **A exigência anterior de plano-sequência foi substituída por planos variados com cortes.** O prompt antigo pedia explicitamente câmera contínua e One take; mudar apenas a quantidade de imagens não corrige essa direção.

## Configuração atual

1. Remover qualquer Start Frame ou End Frame. Carregar todas as imagens em **As Reference**, nesta ordem:
   - **image1.png:** nova imagem da batalha; cenário, luz, relações espaciais e defesa inicial da espada.
   - **image2.png:** ficha do protagonista com capa; identidade, máscara, tatuagem, armadura e equipamento.
   - **image3.png:** ficha de Mom; somente a forma revelada à direita, com seis braços e sem olho âmbar.
2. Conferir os rótulos reais da interface. O prompt usa **@image1, @image2, @image3** nessa ordem; ajustar se a interface numerar diferente.
3. Trocar **One take → Fast** em Tempo. Preservar **24fps**, se o controle de taxa estiver disponível separadamente. Usar **Japanese · 16:9 · 480p · 10s**.
4. Colar **`MOM_FINAL_10S_PROMPT_V07_FAST_REFERENCES.txt`**. Ele solicita sete planos com cortes explícitos. V06 e anteriores são histórico.
5. Conferir o custo real antes de executar. A captura anterior mostrava dez créditos, mas o saldo atual após a tentativa e o preço da nova configuração não foram conferidos.

## Montagem proposta

| Tempo | Plano e função |
| --- | --- |
| 0–1,7 s | Aberto lateral: Mom bloqueia e força o guerreiro a recuar. |
| 1,7–3,5 s | Dois personagens em três quartos, mais próximo: esquiva, contra-ataque e novo bloqueio. |
| 3,5–4,5 s | Detalhe dos fios e do pescoço: a defesa se desloca; Ki reconhece a verdadeira. |
| 4,5–5,1 s | Rosto de Mom: percebe a abertura e diz “なにっ!?”. |
| 5,1–7,6 s | Médio móvel do guerreiro: carrega raio na lâmina e avança dizendo “幻術はもう効かない。見つけた。”. |
| 7,6–9 s | Aberto de impacto: apoio, golpe de espada, separação em silhueta e recuperação. |
| 9–10 s | Médio aberto de desfecho: raio ambiental desintegra o corpo. |

As sete durações são proposta de direção, não execução validada. Manter direção de tela, posição dos corpos, arma, roupas e cenário entre planos. A imagem 1 pode ser recomposta: ela é referência de cena, não enquadramento fixo. O resultado de três referências não garante montagem ou anatomia perfeitas.

O estilo da captura anterior aparece truncado como **1980s Retro Sci…**; manter a escolha do usuário sem inventar o restante do nome. O texto preserva o desenho cel 2D e o acabamento das artes. Nenhuma imagem foi alterada e nenhuma geração foi submetida pelo agente nesta revisão.
