import asyncio
from chat import chat

if __name__ == "__main__":
	chat_instance = chat()
	
	asyncio.run(chat_instance.execute_chat())
	
	# print(chat_instance)