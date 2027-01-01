# Kit de produção do @iacomprosa

`bash _kit/setup.sh` monta tudo em `/home/claude/k`. Produtores em `produtor/`:
- `build.py spec.json out.html` + `export.py out.html pasta prefixo` → carrossel 1080×1350 (7 telas) com checagem visual.
- `capas_lib.py` (capa_carrossel, capa_reel, render) — padrão de capas de 25/11 (cor por pilar + cena + título).
- `render_reel.py reel.html pasta 30 DUR` → quadros 1080×1920; `audio_mix.py narr.mp3 eventos.json saida.wav` → trilha + efeitos + voz.
- `semana8/` é o modelo mais recente (`fast.py` = render rápido com reaproveitamento de quadros; `folha.py` = folha de contato); `semana4/` é o primeiro exemplo completo: `reels4.py` (3 reels com telas desenhadas), `capas4.py` (capas e stories), `c1.json`/`c2.json` (carrosséis), `tempos.json` e `ev_*.json`.

Narração: função `tts` do Supabase (voz Will, CstacWqMhJQlnfLPxRG4). A função `midia` copia o mp3 para o bucket público; o workflow `puxar` traz para `_audios/`.
Manual de marca: `IA_COM_PROSA_BRAND_SYSTEM_CLAUDE.md`.
