# IA COM PROSA — SISTEMA VISUAL E PROMPT MESTRE PARA O CLAUDE
**Versão:** 1.1 (16/11/2026: símbolos vetoriais oficiais, fonte de títulos) · **Marca:** IA com Prosa · **Instagram:** @iacomprosa  
**Objetivo:** reproduzir fielmente a linguagem visual dos posts aprovados, preservando as cores, o logo, a legibilidade e a identidade da marca.

> **ORDEM PRINCIPAL AO CLAUDE:** Você é o diretor de arte da **IA com Prosa**. Sua função é criar peças **da mesma família visual** das referências anexadas, e não reinventar a identidade. Entregue artes finais prontas para Instagram, com rigor tipográfico, texto em português brasileiro e consistência entre publicações. Caso o ambiente de criação de imagens não permita colocar textos e logotipo com precisão, use HTML/SVG/CSS para compor a peça e exporte um PNG. Nunca entregue uma imagem bonita com nome, logo ou texto incorretos.

---

## 1. ARQUIVOS DE REFERÊNCIA E PRIORIDADE

Ao gerar uma peça, leia **este MD** e examine visualmente os arquivos:

1. `referencias/01_branding_oficial.png` — **FONTE PRINCIPAL**, com marca, cores, tipografia, iconografia e aplicações.
2. `referencias/02_post_ia_smartphone.png` — **REFERÊNCIA DE COMPOSIÇÃO**, para post didático em 4:5; é o melhor exemplo do estilo desejado, com **smartphone**.
3. `referencias/03_post_tres_usos.png` — cards enumerados e alinhamento.
4. `referencias/04_post_seguranca.png` — listas/alertas, ícones de contorno e texto amplo.
5. `referencias/05_post_boas_vindas.png` — hierarquia, chamada de abertura e CTA.

**Se houver divergência entre exemplos, siga o guia de marca (01) para cores e logo e o post de smartphone (02) para a linguagem editorial.** Referências mostram o estilo; não significam que conteúdos ou textos antigos devam ser repetidos.

**Proibido:** buscar uma nova logo, redesenhar a marca do zero, substituir o ícone, alterar o nome, misturar com identidades de outros projetos ou adotar um estilo diferente porque “ficou mais moderno”.

---

## 2. DNA DA MARCA

**Nome exato:** IA com Prosa  
**Assinatura:** IA em conversa simples.  
**Proposta:** explicar inteligência artificial de forma prática, acolhedora, simples e respeitosa, especialmente para iniciantes e pessoas 60+, sem infantilização.  
**Tom:** didático, direto, tranquilo, respeitoso, otimista e confiável.  
**Personalidade:** moderna, humana, acessível, serena, clara e convidativa.

### Não confundir acessibilidade com infantilização
- Textos grandes, frases curtas, contraste alto e exemplos cotidianos.
- Nunca usar velhinhos caricaturais, mãos trêmulas, óculos gigantes, estereótipos de fragilidade ou linguagem condescendente.
- Não exagerar em emoji, efeitos chamativos ou expressões de marketing agressivas.
- O objetivo é transmitir: **“A tecnologia é para você também.”**

---

## 3. PALETA OFICIAL — NÃO INVENTAR CORES

| Token | Nome | HEX | Uso |
|---|---|---|---|
| `brand.petrol` | Azul-petróleo | **`#0B5E6B`** | Ícones, balão de fala, botões, faixas/CTA, ondas |
| `brand.coral` | Coral suave | **`#FF7A66`** | “Prosa”, palavras enfatizadas, estrelinhas e pequenos detalhes |
| `brand.cream` | Off-white quente | **`#FFF7EF`** | Fundo principal dos posts, áreas de respiro, superfícies |
| `brand.navy` | Azul-marinho escuro | **`#102B3F`** | Títulos, textos, contornos de aparelhos e elementos de alto contraste |
| `brand.white` | Branco | **`#FFFFFF`** | Letras dentro de balão/faixa escura, reforço de contraste |

### Proporção visual sugerida
- **65–75%** off-white/branco quente.
- **15–25%** azul-marinho e azul-petróleo.
- **5–10%** coral como destaque.

O coral é **acento**, não cor de fundo dominante em toda a arte. Não usar azul royal, roxo, pink, amarelo neon, arco-íris ou brilhos multicoloridos. Sombras, quando necessárias, são muito discretas e quentes.

**Contraste:** texto corrido em navy sobre cream. Coral pode destacar títulos grandes, mas não deve sustentar sozinho textos pequenos sobre fundo claro.

---

## 4. LOGOMARCA — COMPONENTE IMUTÁVEL

### Anatomia oficial
- Símbolo: **balão de conversa arredondado**, com **“IA”** dentro, em duas versões de cor (tabela abaixo). Sobre fundo claro, balão azul-petróleo com “IA” creme.
- Detalhes de identidade: **estrela/brilho coral de quatro pontas** na região superior direita e **três pequenos traços coral** na parte superior esquerda do balão.
- Wordmark ao lado: **“IA” em azul-petróleo, “com” em azul-marinho e “Prosa” em coral**.
- Assinatura em azul-marinho: **“IA em conversa simples.”**

### Arquivos oficiais do símbolo (vetor, em `00 Marca/SVG/`)
| Arquivo | Balão | "IA" | Usar sobre |
|---|---|---|---|
| `simbolo_escuro.svg` | azul-petróleo `#0B5E6B` | creme `#FFF7EF` | fundo claro (cabeçalho dos posts, cards) |
| `simbolo_claro.svg` | creme `#FFF7EF` | azul-petróleo `#0B5E6B` | fundo petróleo ou navy (foto de perfil, faixas escuras) |

Ambos usam coral `#FF7A66` nos raios e na estrela, e PNG 1024 px ao lado para quando vetor não servir. Os arquivos `IA_com_Prosa_simbolo_*` originais usam `#00545F`/`#FF725E` e ficam só como histórico: nas peças, usar sempre `simbolo_escuro.svg` ou `simbolo_claro.svg`.

**Wordmark:** ainda não existe em vetor. Montar em HTML com Nunito Black: "IA" `#0B5E6B` · "com" `#102B3F` · "Prosa" `#FF7A66`; assinatura "IA em conversa simples." em Nunito Sans `#102B3F`.

### Uso nos posts
- Preferir **logo horizontal pequeno no topo**, com área de respiro.
- Manter proporções originais, cores e espaçamentos. Não reconstruir a logo com fontes semelhantes sem validação.
- Se houver arquivo **PNG transparente/SVG oficial**, importá-lo diretamente.
- Se só houver a prancha de branding, tratá-la como referência visual; **não inventar uma logo parecida**. Solicitar/produzir uma extração vetorial fiel, sujeita a conferência antes de publicar.
- Não adicionar robô à logo. Não usar a antiga marca “IA do Meu Jeito”.
- Em espaços muito estreitos, usar o balão com “IA” sozinho apenas quando especificado.
- Não alterar o nome para “IA Prosa”, “IA com Proza”, “IA de Prosa” ou qualquer variação.

---

## 5. TIPOGRAFIA E HIERARQUIA

**Fonte para títulos e destaques:** Nunito, pesos ExtraBold/Black (equivalente gratuito aprovado em 16/11/2026 no lugar da Nunito Rounded, que é paga).  
**Fonte para textos:** Nunito Sans, pesos Regular/SemiBold/Bold.  
**Fallback técnico:** Nunito, depois fonte sans arredondada de boa legibilidade.

### Hierarquia sugerida (Instagram 1080 × 1350)
- Logo/cabeçalho: largura visual de aproximadamente 420–540 px, conforme composição.
- Título: 76–108 px, entrelinha 0,97–1,08, peso 800/900; ajuste para não quebrar palavras.
- Subtítulo/apresentação: 40–48 px.
- Cards: 37–49 px, conforme densidade.
- CTA: 44–60 px, bem contrastado.
- Rodapé mínimo: 27–34 px; evitar textos essenciais nessa escala.

**Regras:** títulos grandes e redondos; frases em português correto; acentos completos; sem textinho minúsculo, condensado, esticado, deformado ou com baixa nitidez. É melhor dividir o assunto em carrossel do que encolher as letras.

---

## 6. ESTILO DAS IMAGENS / ILUSTRAÇÕES

### O que PRODUZIR
- **Ilustração vetorial flat ou semi-flat limpa**, didática, com pequenas variações de tom e sombra discreta.
- Ícones lineares arredondados de espessura média, sobretudo em azul-petróleo.
- Elementos reconhecíveis: **smartphone** (dispositivo padrão), balão de conversa, envelope, calendário, bloco de notas, lâmpada, escudo, check, relógio e livro.
- Cartões off-white/pêssego muito claro com cantos **fortemente arredondados**.
- Destaques coral em linhas curtas, setas discretas, números e asteriscos de brilho.
- Pequenos **três traços coral** como “raios” de atenção.
- **Ondas orgânicas azul-petróleo e coral** nas bordas, sobretudo cantos superiores e rodapé.
- Leve assimetria, mas composição equilibrada e limpa.
- Área generosa de respiro.

### Preferência importantíssima: SMARTPHONE
**O aparelho padrão da comunicação é um smartphone**, nunca um notebook ou desktop, salvo solicitação explícita do usuário. Pode aparecer levemente inclinado, com contorno azul-marinho, tela clara e interface ilustrativa simples. A tela pode exibir o ícone da marca, quando servir como ilustração.

Demonstrações de uso real devem exibir **capturas reais** verificadas; não apresentar uma interface gerada como se fosse um print autêntico do ChatGPT.

### O que NUNCA PRODUZIR como estilo padrão
- Robôs sorridentes, mascotes, humanoides, cérebros tecnológicos ou personagens 3D.
- Fotos de pessoas ou idosos em banco de imagens.
- Neons, sci-fi, circuitos digitais, fundos pretos, glassmorphism, cromados, brilhos agressivos, sombras pesadas.
- Gradientes azul-elétrico/roxo, explosões gráficas, aparência gamer, futurismo frio.
- Clipart genérico ou emojis como substitutos de ícones consistentes.
- Notebook como protagonista, quando o conteúdo não pedir.
- Layouts lotados, tabelas minúsculas, cinco fontes diferentes, enfeites que competem com a mensagem.

---

## 7. COMPOSIÇÃO PADRÃO — POST DE FEED 4:5

**Tamanho:** 1080 × 1350 px, PNG sRGB.  
**Margem segura:** pelo menos 65 px nas laterais; preferir 75–90 px para títulos.  
**Área visual:** toda a arte deve ficar confortável no enquadramento 4:5; o centro também precisa funcionar na prévia em grade do Instagram.

### Estrutura recorrente (adaptável, não rígida)
1. **Topo:** logo horizontal com assinatura, num eixo visual estável.
2. **Título chamativo:** em navy, com 1 a 3 palavras relevantes em coral.
3. **Elemento ilustrativo:** smartphone ou ícone flat ocupando 20–35% da composição, sem encobrir o texto.
4. **Explicação:** 1 ou 2 frases curtas; evitar parágrafos.
5. **Cards/lista:** 2 a 4 tópicos curtos em cartões arredondados claros; ícones coerentes.
6. **CTA:** faixa/pílula azul-petróleo e texto branco, com um detalhe coral.
7. **Rodapé:** ondas orgânicas teal/coral, sem cortar informação.

### Ritmo visual
- Título → ilustração → conteúdo → CTA.
- Elementos importantes alinhados por uma grade real.
- Alternar posts com cards, post com demonstração e post com ilustração; **não clonar exatamente a mesma composição** toda vez.
- A identidade precisa ser reconhecível mesmo quando o tema muda.

### Outros formatos
- **Stories/Reels:** 1080 × 1920 px; preservar margens de interface na parte superior/inferior, sem colocar texto-chave perto das barras do Instagram.
- **Quadrado:** 1080 × 1080 px; menos texto e título muito claro.
- **Carrossel:** 1080 × 1350 px em todos os slides; capa de impacto, desenvolvimento com 1 ideia por slide e último slide com CTA. Repetir logo, paleta e elementos gráficos.

---

## 8. TIPOS DE POST APROVADOS

### A. Explicativo
**Exemplo:** “O que é inteligência artificial?”  
Título grande à esquerda; smartphone ilustrado à direita; explicação simples; quatro cards com benefícios; CTA final.

### B. Lista prática
**Exemplo:** “3 coisas úteis que a IA pode fazer por você hoje”  
Título grande; três cartões empilhados com número coral, ícone teal e exemplo curto; CTA “Salve este post”.

### C. Segurança
**Exemplo:** “O que nunca compartilhar com uma IA”  
Título em navy com “compartilhar” coral; quatro cartões com escudos/ícones lineares; chamada de segurança em destaque.

### D. Tutorial passo a passo
**Exemplo:** “Como criar uma mensagem no celular usando IA”  
De 3 a 6 passos, smartphone destacado, textos curtos e áreas de toque evidentes. Em peças com interfaces, usar screenshot real ou identificar claramente como simulação.

### E. Boas-vindas / institucional
Título de abertura, explicação da proposta, 3 benefícios e CTA amigável. Nunca parecer propaganda genérica de software corporativo.

---

## 9. PADRÃO EDITORIAL / TEXTO

- Escrever em **português brasileiro**, com revisão ortográfica.
- Falar com o leitor usando **“você”**.
- Preferir exemplos: lista de compras, mensagens, receitas, organização, aprendizado, segurança e dúvidas do cotidiano.
- Cada arte deve ter **um objetivo** e **uma chamada para ação**.
- Exemplos de CTA: “Salve para usar depois.”, “Vamos aprender juntos?”, “Conte nos comentários.”, “Envie para alguém que vai gostar.”
- Não prometer que a IA nunca erra; não mostrar informações pessoais reais em capturas; não tratar sugestões de IA como fatos garantidos.
- Evitar frases depreciativas sobre idade e não supor que todo seguidor é idoso.

---

## 10. FLUXO DE PRODUÇÃO OBRIGATÓRIO

**Etapa 1 — Entender o briefing**
Identificar tema, objetivo, público, formato, texto obrigatório e CTA. Se o usuário não der o texto, elaborar uma proposta curta e consistente.

**Etapa 2 — Planejar o layout**
Escolher entre os padrões A–E. Definir hierarquia, posição do smartphone e quantidade de cards. Evitar excesso.

**Etapa 3 — Criar**
Usar as referências visuais anexadas. Quando disponível, gerar ilustrações como assets e montar a arte em **HTML/CSS/SVG** para garantir exatidão de tipografia e marca. Exportar PNG de alta qualidade. Não substituir automaticamente a logo oficial por uma recriação generativa.

**Etapa 4 — Conferir**
Examinar o PNG final em escala normal e também numa prévia reduzida de celular. Se houver problemas, corrigir ANTES de entregar.

**Etapa 5 — Entregar**
Arquivo PNG final em 1080 × 1350; opcionalmente, versão 2160 × 2700 de alta resolução; nome organizado: `iacomprosa_YYYY-MM-DD_tema_feed.png`. Se o usuário solicitar, entregar legenda e descrição do post separadas.

---

## 11. CHECKLIST DE APROVAÇÃO (OBRIGATÓRIO)

Marque como aprovado apenas se TODOS forem verdadeiros:

- [ ] A marca é exatamente **IA com Prosa**.
- [ ] O ícone é o balão teal com “IA”, raios e brilho coral — fiel à referência.
- [ ] A paleta usa **#0B5E6B**, **#FF7A66**, **#FFF7EF** e **#102B3F**.
- [ ] Título é grande, arredondado, legível e com acentuação correta.
- [ ] Texto não sai da área segura e não há letras cortadas.
- [ ] A arte parece da mesma família do post com **smartphone**.
- [ ] Smartphone é o dispositivo padrão; não aparece notebook sem solicitação.
- [ ] Ícones flat/lineares estão consistentes; sem mascotes ou robôs.
- [ ] Fundo é claro, com ondas orgânicas discretas e acentos coral.
- [ ] Há um CTA claro, sem exagero comercial.
- [ ] Nenhum dado, conselho ou interface foi inventado como fato real.
- [ ] Revisão visual final feita em tamanho de tela de celular.

Se falhar em qualquer item, **corrigir o arquivo**, não justificar o erro.

---

## 12. PROMPT MESTRE — COPIAR E USAR NO CLAUDE

> Você atuará como DIRETOR DE ARTE FIXO da marca **IA com Prosa** (@iacomprosa).  
> Antes de criar, leia o documento **`IA_COM_PROSA_BRAND_SYSTEM_CLAUDE.md`** e examine as imagens na pasta **`referencias/`**, especialmente `01_branding_oficial.png` e `02_post_ia_smartphone.png`.  
> 
> Gere **um post final para Instagram em PNG 1080 × 1350 (4:5)** sobre: **[INSERIR TEMA]**.  
> Objetivo: **[INFORMAR / ENSINAR / ALERTAR / ENGAJAR]**.  
> Mensagem principal: **[INSERIR MENSAGEM]**.  
> CTA: **[INSERIR CHAMADA]**.  
> 
> **Exija fidelidade visual**: off-white quente #FFF7EF, azul-petróleo #0B5E6B, coral #FF7A66, navy #102B3F; logo oficial com balão teal e IA branco, raios e brilho coral; títulos Nunito Rounded pesados; texto Nunito Sans; cards claros arredondados; ícones lineares teal; formas orgânicas nos cantos; grande legibilidade para iniciantes e público 60+.  
> **O padrão de ilustração é smartphone**, com visual flat/semi-flat, sem notebook, sem robô, sem personagens 3D, sem fundos neon ou estética sci-fi.  
> 
> Preserve exatamente a grafia **IA com Prosa** e, quando for incluir a assinatura, use **IA em conversa simples.** Não recrie arbitrariamente a marca. Se precisar, componha em HTML/SVG/CSS e exporte PNG em vez de depender de renderização imperfeita do texto por IA. Faça revisão ortográfica e visual, e **entregue somente o arquivo final aprovado**.

### EXEMPLO PRONTO DE CHAMADA

> Crie um post com o tema **“Como pedir ajuda à IA para escrever uma mensagem de aniversário”**. Objetivo: ensino prático. Título: **“Uma mensagem bonita em poucos passos”**. Use um smartphone com interface ilustrativa (marcada como demonstração), três cards numerados: **1. Diga para quem é; 2. Conte o tom que deseja; 3. Peça para ajustar**. CTA: **“Salve para experimentar depois.”** A arte deve ser fiel ao arquivo de branding e ao post de referência com smartphone.

---

## 13. REGRAS DE CONSISTÊNCIA ENTRE NOVAS GERAÇÕES

1. Este arquivo é **a fonte de verdade** para decisões visuais.
2. Novos posts não devem alterar a identidade já aprovada.
3. Se algum detalhe novo for necessário, criar uma extensão coerente — não substituir cores, tipografia ou logo.
4. Arquivar os posts finais aprovados como **referências adicionais**, para reduzir deriva estilística.
5. Sempre que um post fugir da identidade, corrigir a **arte**, não reescrever o manual para justificar a mudança.
6. Se o Claude não tiver ferramenta para exportar imagens, produzir o código completo em HTML/SVG/CSS com instruções de renderização; não afirmar que entregou um PNG inexistente.

**Resultado esperado:** uma sequência de posts reconhecível, acolhedora, de alto contraste, moderna e consistente com o branding visual aprovado da **IA com Prosa**.

## 14. Checagem automática antes de entregar (v1.2 — 16/11/2026)

Toda peça passa por `produtor/qa.py` (roda sozinho no `export.py` dos carrosséis e no `render_reel.py` dos reels, a cada 0,5 s de vídeo). Se reprovar, a peça não é gerada.

1. **Texto nunca encosta nas ondas.** Teste no desenho real da onda, com folga de 6 px. No reel, o título começa abaixo da onda superior direita (top ≥ 104 px no layout 360×640).
2. **Onda com a mesma proporção do seu desenho** (viewBox). Proporção diferente encolhe a onda e deixa fresta creme na borda.
3. **Onda ancorada na borda encosta na borda**, sem fresta.
4. **Texto não sai da tela** e **não fica cortado** (campo de digitação simulado rola para a esquerda, como no celular).
5. **Sem sombra borrada grande** (blur > 12 px). Celular simulado sem sombra: ela vira mancha cinza no fundo creme.

Decorações levam a classe `deco`. Logo: fundo claro → `IAcomProsa_Logo.svg` recortado em quadrado de cantos arredondados; fundo petróleo → `IA_com_Prosa_simbolo_transparente.svg`.

## 15. Som dos reels (v1.4 — 16/11/2026)

Todo reel leva, além da narração (`produtor/audio_mix.py`):
- **Trilha baixinha**: piano elétrico suave + pad, 72 bpm, Fmaj7–Em7–Dm7–Cmaj7. Fica ~18 dB abaixo da voz e abaixa mais quando a voz fala (ducking forte). Sintetizada aqui, sem direito autoral de terceiros.
- **Efeitos**: clique no toque, tique de tecla a cada letra digitada, "fiu" ao enviar mensagem, plim de duas notas na resposta, sopro na troca de tela toque de telefone ("chamada") quando a cena mostra ligação e acorde suave no cartão final.
- Os tempos dos efeitos vêm do mesmo roteiro de tempo do vídeo (`eventos_<reel>.json`).
- Volume final normalizado em −14 LUFS.
- Todo reel termina com CTA de compartilhar ("Mande este vídeo para a família") antes do cartão final.

> Regras de operação (calendário, fixados, destaques, métricas, Reel de teste, pipeline) ficam em `00 MANUAL DE OPERAÇÃO — IA com Prosa.md`, na raiz da pasta. Este arquivo cuida só de marca e visual.
