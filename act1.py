import openai
import textwrap

openai.api_key = "YOUR_OPENAI_API_KEY"

def refine_essay(essay_text):
    prompt = (
        "Refine the following AI-generated essay and suggest ways to enhance writing skills. "
        "Make the essay longer, more detailed, and provide actionable advice for improvement:\n\n"
        f"{essay_text}\n\n"
        "Refined Essay and Suggestions:"
    )
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000,
        temperature=0.7,
    )
    return response['choices'][0]['message']['content']

class EssayRefinerMemory:
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        self.history.append({"role": role, "content": content})

    def get_messages(self):
        return self.history

def refine_essay_with_memory(essay_text, memory, system_role="You are an expert writing coach."):
    # Add system prompt for role-based response
    if not memory.history:
        memory.add_message("system", system_role)
    # Add user essay
    memory.add_message("user", (
        "Refine the following AI-generated essay and suggest ways to enhance writing skills. "
        "Make the essay longer, more detailed, and provide actionable advice for improvement:\n\n"
        f"{essay_text}\n\n"
        "Refined Essay and Suggestions:"
    ))
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=memory.get_messages(),
        max_tokens=1000,
        temperature=0.7,
    )
    # Add assistant response to memory
    memory.add_message("assistant", response['choices'][0]['message']['content'])
    return response['choices'][0]['message']['content']

def save_to_file(content, filename="refined_essay.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    print("Paste your AI-generated essay (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    essay = "\n".join(lines)
    result = refine_essay(essay)
    print("\n--- Refined Essay and Suggestions ---\n")
    print(textwrap.fill(result, width=100))
    save_to_file(result)
    print("\nThe refined essay and suggestions have been saved to 'refined_essay.txt'.")