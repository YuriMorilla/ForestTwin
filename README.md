# ForestTwin AI 🌲

Protótipo (MVP) de plataforma de monitoramento inteligente para florestas
plantadas de eucalipto. **Este não é o produto final** — é um protótipo
visual para demonstração, com dados 100% simulados (porém coerentes).

## Como executar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Status do projeto

- [x] Etapa 1 — Estrutura do projeto, tema visual e Dashboard
- [ ] Etapa 2 — Página Talhões (mapa Folium)
- [ ] Etapa 3 — Páginas Clima e Vegetação
- [ ] Etapa 4 — Página Incêndios
- [ ] Etapa 5 — Página IA (assistente de regras)
- [ ] Etapa 6 — Página Simulador

## Estrutura

```text
ForestTwin/
├── app.py                  # Ponto de entrada (Dashboard)
├── pages/                  # Páginas adicionais (multipage Streamlit)
├── components/             # Componentes de UI reutilizáveis (cards, gráficos, sidebar)
├── services/                # Geração de dados simulados e regras de "IA"
├── data/simulated/         # Espaço reservado para datasets simulados persistidos
├── assets/                  # Imagens, ícones, etc.
└── utils/                  # Configurações e tema visual
```
