# 📚 AgentAI Edu — Sistema de Agentes Inteligentes para Estudos

**AgentAI Edu é uma plataforma baseada em Inteligência Artificial Multiagente (CrewAI), desenvolvida para guiar estudantes no aprendizado de temas complexos, gerando explicações claras, quizzes de revisão e planos de estudo totalmente personalizados.

<p align="center">
  <img src="Img/logoAI.png" alt="AgentAI Biz Logo" width="320"/>
</p>

---

## 🧭 Visão Geral

Estudar temas difíceis exige organização, clareza e acompanhamento adequado.  
O **AgentAI Edu** utiliza múltiplos **agentes inteligentes** trabalhando de forma colaborativa para gerar automaticamente:

- 📘 **Explicações simplificadas de qualquer tema**  
- 🧠 **Quizzes de revisão com gabarito**  
- 📅 **Planos de estudo personalizados**  
- 📊 **Relatórios de progresso do aluno**  

Tudo isso em **minutos**, com relatórios exportáveis em **Markdown e PDF**.

---

## 🤖 Estrutura Multiagente

O sistema é composto por quatro agentes principais, coordenados pelo framework **CrewAI**:

| Agente | Função |
|--------|--------|
| 📘 **TopicExplainerAgent** | Explica o tema solicitado de forma clara, com exemplos e analogias. |
| 🧠 **QuizGeneratorAgent** | Gera quizzes de múltipla escolha com gabarito baseado no tema estudado. |
| 📅 **StudyPlannerAgent** | Cria planos de estudo personalizados de acordo com o tempo e o objetivo do aluno. |
| 📊 **ProgressTrackerAgent** | Sugere métricas, checkpoints e acompanhamento da evolução do aprendizado. |

Esses agentes operam de forma **sequencial e colaborativa**, garantindo coerência entre todos os aspectos do negócio.

---

## 🚀 Funcionalidades Principais

✅ Login com autenticação via SQLite
✅ Formulário para escolha de tema, nível do aluno e objetivo de estudo
✅ Geração automática de arquivos .md e .pdf
✅ Conversão Markdown → PDF com layout educacional profissional
✅ TABS interativas para visualizar: Resumo, Quiz, Plano e Downloads
✅ Download individual dos relatórios gerados
✅ Interface moderna com Streamlit Option Menu
✅ Execução orquestrada pelo framework CrewAI

---

## 🏗️ Arquitetura e Tecnologias

**Principais componentes do sistema:**

| Módulo | Descrição |
|--------|------------|
| `app.py` | Interface principal e lógica de login/navegação |
| `edu_components.py` | Definição dos agentes de IA e comportamentos de estudo |
| `edu_tasks.py` | Tarefas sequenciais atribuídas aos agentes CrewAI |
| `edu_utils.py` | Utilitários de leitura, salvamento e conversão MD → PDF|
| `edu_tools.py` | Funções auxiliares para validação e cálculo |
| `biz_output/` | Diretório de saída dos relatórios gerados |

**Tecnologias utilizadas:**

- 🧠 [CrewAI](https://pypi.org/project/crewai/) — Coordenação de agentes inteligentes  
- 💾 SQLite — Banco de dados local de usuários  
- 🎨 Streamlit — Interface web interativa  
- 🧾 ReportLab + Markdown2 — Conversão e geração de PDFs  
- 🧩 Python 3.10+ — Base de execução  

---

📍 **Autor:** [Paulo Vinicius Meireles]  
📫 **Contato:** ✉️ viniciusmeireles@gmail.com
🧩 **Framework Base:** [CrewAI](https://github.com/vinymeireles/AgentAI-edu)
📅 **Versão:** 1.0  - 2025