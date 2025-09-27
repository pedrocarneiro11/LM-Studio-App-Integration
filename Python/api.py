# TODO: DESENVOLVER UMA API QUE PEGUE O RESULT DA FUNÇÃO EXECUTE_CHAT, E ENVIE PARA O SCRIPT.JS

# TODO: a resposta da request está serializada no JSON, então no JS tem que desserializar

# TODO: DESSERIALIZAR O STRING DO JAVASCRIPT E MANDAR PARA O PROMPT DA FUNÇÃO get_chat_response()

from flask import Flask, jsonify, request

import asyncio
from chat import chat

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def get_chat_response():
    prompt = request.json.get('prompt', chat.example_prompt)

    #Testando prompt em portugues
    selected_language = request.json.get('language', chat.initial_prompt_english)
    chat_instance = chat()

    result = asyncio.run(chat_instance.execute_chat(selected_language + prompt))
    return jsonify({"response: ": str(result)})

if __name__ == '__main__':
    app.run(debug=True)



# chat_instance = chat.chat()
# chat_instance.execute_chat()
# 
# answer = chat_instance.execute_chat().result
# print(answer)




#    app = Flask(__name__)
#    
#    
#    @app.route('/data', methods=['GET'])
#    def get_data():
#        return jsonify({"message": "Hello from Python!"})
#    
#    if __name__ == '__main__':
#        app.run(debug=True)