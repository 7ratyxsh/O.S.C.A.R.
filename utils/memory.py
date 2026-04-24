# Simple in-session memory
memory_store = {}

def remember(key, value):
    memory_store[key] = value

def recall(key):
    return memory_store.get(key)
