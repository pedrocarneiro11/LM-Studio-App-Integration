import lmstudio as lms
import PySimpleGUI as sg
import asyncio

class chat:
    def __init__(self):
        pass

    example_prompt = "What is the meaning of life?"

    LLM_model = "deepseek/deepseek-r1-0528-qwen3-8b"

    # TODO: mudar o valor da linguagem pelo select do front end
    # 1 for english, 2 for portuguese
    language = 2

    initial_prompt_english = "You are a helpful assistant. Respond only in English"

    initial_prompt_portuguese = "Você é um assistente de chat. Responda apenas em português brasileiro"

    # Recebe os valores do input
    async def execute_chat(self, prompt):
        async with lms.AsyncClient() as client:
            model = await client.llm.model(self.LLM_model)
            if chat.language == 1:
                result = await model.respond(chat.initial_prompt_english + prompt)
            else:
                result = await model.respond(chat.initial_prompt_portuguese + prompt)
            # result = await model.respond(prompt)

        print(result)
        
        return result

