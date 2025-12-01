# edu_components.py
from crewai import Agent, Task, LLM
from textwrap import dedent
import os

class EduAgents:
    def __init__(self):
        # model string pode ser alterada conforme seu provedor
        self.llm = LLM(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

    def topic_explainer(self):
        return Agent(
            role="TopicExplainerAgent",
            goal=dedent("""
                Explicar o tema de forma clara e acessível, com definições, exemplos e analogias.
                Produzir um resumo em markdown apropriado para estudantes.
            """),
            backstory=dedent("""
                Sou um tutor experiente que ensina de maneira simples e estruturada.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=6,
            allow_delegation=False
        )

    def quiz_generator(self):
        return Agent(
            role="QuizGeneratorAgent",
            goal=dedent("""
                Gerar um pequeno questionário de revisão (múltipla escolha + gabarito) sobre o tema.
            """),
            backstory=dedent("""
                Crio perguntas didáticas que reforçam os pontos chave do tema.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=4,
            allow_delegation=False
        )

    def study_planner(self):
        return Agent(
            role="StudyPlannerAgent",
            goal=dedent("""
                Montar um plano de estudos semanal / mensal adaptado ao tempo disponível e ao nível do aluno.
            """),
            backstory=dedent("""
                Sou um planejador didático que divide o conteúdo em blocos sequenciais com metas.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=6,
            allow_delegation=False
        )

    def progress_tracker(self):
        return Agent(
            role="ProgressTrackerAgent",
            goal=dedent("""
                Sugerir formas de acompanhar progresso e métricas simples (checklists, testes, metas).
            """),
            backstory=dedent("""
                Ajudo a definir indicadores fáceis para monitorar evolução nos estudos.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=4,
            allow_delegation=False
        )


class EduTasks:
    def explain_task(self, agent, profile):
        description = dedent(f"""
            Explique o tema: {profile}
        """)
        expected = dedent("""
            Resumo em markdown cobrindo:
            - visão geral
            - definições
            - exemplos práticos
            - recursos sugeridos
        """)
        return Task(description=description, expected_output=expected, agent=agent, output_file="resumo_tema.md")

    def quiz_task(self, context, agent, profile):
        description = dedent(f"""
            Gere um quiz com 5 perguntas (múltipla escolha) sobre: {profile}
        """)
        expected = dedent("""
            Arquivo markdown com perguntas e gabarito (apendado ao resumo ou separado).
        """)
        return Task(description=description, expected_output=expected, context=context, agent=agent, output_file="quiz.md")

    def plan_task(self, context, agent, profile):
        description = dedent(f"""
            Crie um plano de estudos com distribuição semanal/mensal com base no tempo disponível.
        """)
        expected = dedent("""
            Plano detalhado em markdown pronto para conversão em PDF.
        """)
        return Task(description=description, expected_output=expected, context=context, agent=agent, output_file="plano_estudos.md")

    def track_task(self, context, agent, profile):
        description = dedent(f"""
            Sugira métricas de progresso e um checklist de avaliação.
        """)
        expected = dedent("""
            Seção de acompanhamento para acrescentar ao plano de estudos.
        """)
        return Task(description=description, expected_output=expected, context=context, agent=agent, output_file="plano_estudos.md")
