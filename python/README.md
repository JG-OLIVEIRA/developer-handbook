# Python: trilha de estudos

Materiais de estudo sobre Python, dos fundamentos aos dashboards com Streamlit.

## Ordem sugerida

Siga a ordem da tabela: os itens 1 e 2 cobrem os fundamentos; os itens 3 a 5, a implementação.

| # | Tema | Finalidade |
|---|------|------------|
| 1 | [Fundamentos e estruturas de dados](#1-fundamentos-e-estruturas-de-dados) | Fundamentos |
| 2 | [Funções](#2-funções) | Fundamentos |
| 3 | [Interfaces com Tkinter](#3-interfaces-com-tkinter) | Implementação |
| 4 | [Consumo de APIs](#4-consumo-de-apis) | Implementação |
| 5 | [Dashboards com Streamlit](#5-dashboards-com-streamlit) | Implementação |

**Legenda:** 🎥 vídeo · 📄 leitura · `PT` em português · `EN` em inglês

---

## 1. Fundamentos e estruturas de dados

- 📄 [O tutorial do Python](https://docs.python.org/pt-br/3/tutorial/index.html) `PT`\
  Tutorial oficial, da sintaxe básica às exceções e classes.
- 📄 [Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html) `PT`\
  Listas, tuplas, conjuntos, dicionários e técnicas de iteração.

## 2. Funções

- 🎥 [Python Intermediário: como usar *args e **kwargs](https://www.youtube.com/watch?v=_Yud0vwb4LU) `PT`\
  Funções que recebem um número indeterminado de argumentos.
- 🎥 [Aula 4.7: **kwargs](https://www.youtube.com/watch?v=Y2KIzdjXKi4) `PT`\
  Aula curta, só sobre `**kwargs`, de um curso para iniciantes.

## 3. Interfaces com Tkinter

- 🎥 [Calculadora com Python e Tkinter](https://www.youtube.com/watch?v=J_ThzcfytGk) `PT`\
  Posicionamento dos elementos e bind de eventos em uma calculadora completa.

## 4. Consumo de APIs

- 📄 [5 day weather forecast (OpenWeather)](https://openweathermap.org/api/forecast5) `EN`\
  Parâmetros, exemplos de chamada e formato da resposta da API de previsão.

## 5. Dashboards com Streamlit

- 🎥 [Upload de arquivo e apresentação de gráfico com Streamlit, Plotly e Pandas](https://www.youtube.com/watch?v=6fvxp4a1NlM) `PT`\
  Página que lê um CSV, gera um DataFrame e mostra um gráfico interativo.
- 📄 [Chart elements (Streamlit)](https://docs.streamlit.io/develop/api-reference/charts) `EN`\
  Referência oficial dos gráficos disponíveis, inclusive Plotly.

---

## Repositórios

Meus repositórios em que os temas desta trilha aparecem na prática.

| Repositório | O que pratica | Seções |
|-------------|---------------|--------|
| [`python-exercises`](https://github.com/JG-OLIVEIRA/python-exercises) | Exercícios curtos com tema de futebol, das variáveis a `*args` e `**kwargs`. | 1 e 2 |
| [`basic-calculator`](https://github.com/JG-OLIVEIRA/basic-calculator) | Calculadora em Tkinter que avalia expressões com `ast`, sem `eval`. | 1 a 3 |
| [`weather-app`](https://github.com/JG-OLIVEIRA/weather-app) | Previsão do tempo com a API do OpenWeather e interface em Streamlit. | 4 e 5 |
| [`dashboard-world-cup`](https://github.com/JG-OLIVEIRA/dashboard-world-cup) | Dashboard das Copas de 1930 a 2014 com Streamlit, Pandas e Plotly. | 5 |
