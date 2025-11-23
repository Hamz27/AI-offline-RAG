from .rag import ask_ollama

def agent(task):
    plan = ask_ollama(f"Rencanakan langkah untuk tugas ini:\n{task}")
    execution = ask_ollama(f"Laksanakan rencana berikut:\n{plan}")
    feedback = ask_ollama(f"Evaluasi hasil berikut:\n{execution}")
    return {"plan": plan, "execution": execution, "feedback": feedback}
