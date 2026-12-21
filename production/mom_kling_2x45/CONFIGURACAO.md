# Como preparar as duas partes no Kling

**HISTÓRICO SUPERADO. Samuel corrigiu: uma única cena completa de 45 s agora. Usar `../mom_kling_45s_final/`. Não enviar estes dois prompts como fluxo atual.**

O pacote usa **as duas fichas já existentes**, sem redesenhar ou recortar as artes.

1. Abrir **Kling 4.5 Preview** no modo de referências. Conferir na tela atual que **45 segundos** e **Generate Free / Use free generation** estão disponíveis e que há **duas tentativas gratuitas**. O agente não conferiu a conta nem executou geração.
2. Anexar **image1.png**, protagonista com capa, e **image2.png**, Mom, como **As Reference / Reference images**. Não usar Start/End Frame. Conferir que os tokens exibidos são `@image1` e `@image2`; ajustar os nomes do prompt se a interface numerar diferente.
3. Selecionar **45 s**, **16:9** e a resolução coberta pela gratuidade. A tela anterior de 45 s usava 480p; escrever “4K” não muda esse seletor. Não pressupor 1080p gratuito.
4. O vídeo de exemplo usa montagem. Se o Kling direto oferecer **Director**, usar esse modo para planos dirigidos. O seletor **Tempo → Fast** pertence à interface Anime Studio mostrada antes; só aplicá-lo se estiver presente na tela usada. O prompt já descreve ritmo FAST e cortes. **One take não corresponde a esta proposta.**
5. Colar somente **PARTE_01_45S_PROMPT.txt** no primeiro envio. Ele tem menos de 4.500 caracteres. As versões `DIRECAO_COMPLETA` no repositório são desenvolvimento, não o texto de colar.
6. Rever o primeiro resultado **antes** da segunda geração: desenho 2D, seis braços, golpes e apoio, técnicas e falas, forma desperta, olho esquerdo, arma e posições finais. Arquivar o MP4 original.
7. Adaptar **PARTE_02_45S_PROMPT_BASE.txt** ao fim real do primeiro vídeo. A segunda parte já tem coreografia, mas seu primeiro estado ainda depende da saída anterior. Se preciso, extrair um quadro para apoiar continuidade e atualizar os tokens; não adicionar imagem por conta própria sem ajustar o texto.
8. Só então conferir a segunda gratuidade e executar a parte 2. Receber o MP4 e verificar a montagem das partes.

**Imagem 1:** identidade do guerreiro e capa. **Imagem 2:** somente Mom revelada, na metade direita da ficha. A versão velada não entra como segunda entidade. Cenário, mapa, luz e regras físicas são definidos no texto. A imagem de batalha V06 continua arquivada e não faz parte dos dois slots atuais.

A evolução descrita é proposta: Ki compacto branco-azulado, tatuagem e fissuras existentes luminosas, postura mais firme e olho esquerdo vermelho. Amaterasu atinge o nó real dos fios; Mom continua lutando até ele ganhar a abertura para a espada elétrica. Não consumir a segunda tentativa se a primeira terminar em estado incompatível sem antes adaptar o prompt.
