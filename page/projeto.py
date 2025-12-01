import streamlit as st
import os

# ======================================
# 🔧 Configurações iniciais
# ======================================
st.set_page_config(page_title="AgentAI Biz - Sistema de IA para Negócios", page_icon="💼", layout="wide")

if os.path.exists("style.css"):
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ======================================
# 🎯 Cabeçalho do Projeto
# ======================================
def render_projeto():
    st.title("🎓 Projeto: AgentAI Edu — Sistema de Agentes Inteligentes para Estudos")

    st.markdown("""
O **AgentAI Edu** é um sistema baseado em **IA Multiagente**, desenvolvido para auxiliar estudantes a aprender temas complexos por meio de explicações claras, quizzes inteligentes, planos de estudo personalizados e acompanhamento da evolução — tudo gerado automaticamente em **Markdown e PDF**.

---

## 🧭 Cenário Atual da Educação

Estudar conteúdos difíceis demanda organização, clareza e estratégias eficientes de aprendizagem.  
Porém, muitos estudantes enfrentam desafios que prejudicam o desempenho:

- ❌ Falta de explicações simplificadas e adequadas ao próprio nível  
- ❌ Pouca capacidade de revisar conteúdos de forma estruturada  
- ❌ Dificuldade em organizar um cronograma de estudos eficiente  
- ❌ Falta de acompanhamento sobre o progresso e metas alcançadas  

O **AgentAI Edu** surge como uma solução tecnológica para tornar o aprendizado mais rápido, personalizado e acessível.

---

## ⚙️ Desafios Identificados

Aprender de forma eficiente exige foco, planejamento e revisão constante.  
Os principais desafios observados são:

- 📘 Explicações extensas, confusas ou muito técnicas  
- 🧠 Ausência de ferramentas rápidas para revisão e testes  
- 📅 Desorganização nos hábitos e cronogramas de estudo  
- 📊 Falta de métricas para avaliar evolução real de aprendizado  

A proposta é utilizar **agentes de IA colaborativos** que trabalham em conjunto para criar uma experiência educacional guiada, clara e personalizada.

---

## 🤖 Solução Multiagente — O Cérebro do Estudo Inteligente

O **AgentAI Edu** utiliza uma arquitetura de múltiplos agentes, onde cada agente é responsável por uma etapa essencial do processo de aprendizagem.

Essa estrutura permite que:

> **Explicação → Revisão → Planejamento → Acompanhamento**  
> ocorram de maneira totalmente integrada e coerente.

---

## 👥 Agentes de IA e suas Funções

### 📘 TopicExplainerAgent  
Explica o tema solicitado de forma clara e didática, utilizando exemplos, analogias e linguagem acessível.

### 🧠 QuizGeneratorAgent  
Gera quizzes de múltipla escolha com gabarito, permitindo revisão rápida e eficaz.

### 📅 StudyPlannerAgent  
Cria planos de estudo personalizados considerando nível, tempo disponível e objetivo do aluno.

### 📊 ProgressTrackerAgent  
Sugere métricas, metas, checkpoints e recomendações para acompanhar o avanço do estudante.

---

## 🎯 Objetivos do Projeto

O objetivo do **AgentAI Edu** é democratizar o acesso a ferramentas de aprendizagem inteligentes.

Principais objetivos:

- 🤖 Automatizar conteúdos educacionais personalizados  
- 📘 Fornecer explicações claras de qualquer tema  
- 🧠 Oferecer revisões eficazes por meio de quizzes  
- 📅 Criar planos de estudo realistas e adaptados ao aluno  
- 📊 Acompanhar o progresso com métricas simples e úteis  
- 📄 Gerar relatórios automáticos em **Markdown e PDF**  

A plataforma reduz drasticamente o tempo gasto tentando organizar e revisar conteúdos, sem perder a qualidade pedagógica.

---

## 💡 Tecnologia e Metodologia

O projeto utiliza o **framework CrewAI**, que orquestra múltiplos agentes especializados em explicação, revisão, planejamento e análise de progresso.

### Tecnologias utilizadas:

- 🧠 **CrewAI Framework** — coordenação dos agentes inteligentes  
- 🔄 **Arquitetura Multiagente** — tarefas encadeadas e integradas  
- 💾 **SQLite + Streamlit** — login, autenticação e interface web  
- 🧾 **ReportLab + Markdown2** — geração de PDFs educacionais  
- 📂 **Modularidade completa** — expansão simples para novos agentes  

---

## 🧩 Fluxo ReAct (Reasoning + Action)

Metodologia aplicada pelos agentes:

1. **Thought (Análise)** — o agente interpreta o tema e o perfil do aluno  
2. **Action (Ação)** — gera explicações, quizzes ou planos  
3. **Observation (Avaliação)** — ajusta a resposta conforme o contexto  
4. 🔁 **Repete** até que o material final esteja ideal

---

## 🚀 Resultados Esperados

Com o AgentAI Edu, os resultados esperados são:

- ⚡ Geração instantânea de explicações e planos  
- 🧠 Quizzes de alta qualidade com gabarito  
- 📘 Resumo completo e didático  
- 📅 Cronogramas claros e realistas  
- 📊 Indicadores de progresso úteis  
- 💻 PDFs prontos para impressão ou compartilhamento  

Esse conjunto transforma completamente a maneira como estudantes organizam e consomem conhecimento.

---

## 🗂️ Conclusão

O **AgentAI Edu** representa um novo paradigma no estudo personalizado.

Ao unir agentes inteligentes especializados em explicação, revisão e planejamento, a plataforma cria uma experiência:

- ✅ mais rápida  
- ✅ mais organizada  
- ✅ mais clara  
- ✅ mais eficiente  

Essa combinação inaugura a era do **Study Plan Assistido por IA**, tornando o aprendizado mais acessível, moderno e envolvente.  
""")