# Note: assumes use of an async function or the "python -m asyncio" asynchronous REPL
# Requires Python SDK version 1.5.0 or later
import lmstudio as lms
import asyncio

LLM_model = "deepseek/deepseek-r1-0528-qwen3-8b"

async def main():
    async with lms.AsyncClient() as client:
        model = await client.llm.model(LLM_model)
        result = await model.respond("What is the meaning of life?")

    print(result)

if __name__ == "__main__":
    asyncio.run(main())