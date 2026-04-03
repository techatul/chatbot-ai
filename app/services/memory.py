from collections import defaultdict

memory_store = defaultdict(list)

def get_memory(session_id):
    return memory_store[session_id]

def update_memory(session_id, question, answer):
    memory_store[session_id].append((question, answer))