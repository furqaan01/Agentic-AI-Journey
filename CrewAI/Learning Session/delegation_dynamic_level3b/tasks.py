from crewai import Task

def autonomous_task(manager, topic):
    return Task(
        description=f"""
You must produce a final mini-tutorial on **{topic}**.

Follow EXACT steps:

---

### STEP 1 – Call researcher  
Action: Concept Researcher  
Action Input: "Research {topic} and return short structured notes (max 500 words). Include:
- Definition
- How it works
- Benefits
- Limitations
- 1 real-world use case"

Wait for the researcher response.

---

### STEP 2 – Call tutor  
Action: Tutor Agent  
Action Input: "Using the ABOVE notes, create a 4–6 paragraph beginner tutorial. Keep it short and clear."

Wait for the tutor response.

---

### STEP 3 – Review  
If the tutorial is unclear:
Action: Tutor Agent  
Action Input: "Rewrite and improve clarity. Keep it short."

---

### STEP 4 – Final Output  
Return ONLY the final tutorial. NO planning text.

---

IMPORTANT:
- Use EXACT Action labels: Concept Researcher, Tutor Agent  
- Do NOT write research or tutorial yourself. Only delegate.

""",
        agent=manager,
        expected_output="Final mini-tutorial"
    )
