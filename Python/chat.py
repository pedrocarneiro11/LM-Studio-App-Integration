import lmstudio as lms
import PySimpleGUI as sg
import asyncio

class chat:
    def __init__(self):
        pass

    LLM_model = "deepseek/deepseek-r1-0528-qwen3-8b"

    # Recebe os valores do input
    async def execute_chat(self, prompt):
        async with lms.AsyncClient() as client:
            model = await client.llm.model(self.LLM_model)
            result = await model.respond(prompt)

        print(result)
        
        return result

