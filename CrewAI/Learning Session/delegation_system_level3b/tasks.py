from crewai import Task

def delegation_flow(a1,a2,a3,topic):
    t1 = Task(
        description=f"Break the topic **{topic}** into subtasks for research and explanation. "
                    f"Output only the subtasks as a numbered list.",
        agent=a1,
        expected_output="List of subtasks such as research → explanation → final summary."
    )

    t2 = Task(
        description=f"Research the topic: **{topic}**. Provide structured notes: "
                    "- definition\n- how it works\n- benefits\n- limitations\n- 1 use case",
        agent=a2,
        expected_output="Well-structured technical notes"
    )

    t3 = Task(
        description="Convert the above research notes into a beginner-friendly tutorial "
                    "(4–6 short paragraphs, crisp style).",
        agent=a3,
        expected_output="Final tutorial"
    )

    return [t1, t2, t3]
