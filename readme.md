# LM Studio App Integration

Olá, eu criei essa aplicação com a intenção de estudar e aprender a criar APIs para integrar modelos de LLM rodando localmente na minha máquina com aplicações front end.

Este projeto integra uma interface web com uma LLM (Large Language Model) rodando localmente via LM Studio, permitindo que o usuário envie perguntas e receba respostas diretamente pelo navegador.

## Stack Utilizada
- **Python**: Backend com Flask para servir a API e renderizar páginas.
- **Flask**: Framework web utilizado para criar rotas e servir o frontend.
- **ReactPy**: Utilizado para componentes reativos no frontend Python.
- **HTML/CSS/JavaScript**: Interface web, scripts para interação com a API e estilização.

## Estrutura do Projeto
- `main.py`: Inicializa o servidor Flask e integra o ReactPy.
- `Python/api.py`: API Flask que recebe prompts do frontend e retorna respostas da LLM.
- `Python/chat.py`: Lógica para comunicação com a LLM.
- `static/`: Arquivos estáticos (JS, CSS).
- `templates/`: Templates HTML para renderização das páginas.

## Como Funciona
1. O usuário digita uma pergunta na interface web.
2. O JavaScript (`static/script.js`) envia o texto para a API Flask (`/chat`).
3. O backend processa o prompt, consulta a LLM via LM Studio e retorna a resposta.
4. A resposta é exibida na página.

## Requisitos
- **Python 3.12+**
- **LM Studio** instalado e rodando localmente com uma LLM configurada.
- Instalar dependências do projeto:
  ```bash
  pip install -r requirements.txt
  ```

## Como Usar
1. Inicie o LM Studio e carregue uma LLM local.
2. No arquivo chat.py, substitua a variável "LLM_model" com o nome da LLM que você irá carregar no LM Studio(eu usei como exemplo a LLM "deepseek/deepseek-r1-0528-qwen3-8b" da DeepSeek)
3. Execute o backend Flask:
   ```bash
   python main.py
   ```
4. Acesse `http://127.0.0.1:5000` no navegador.
5. Digite seu prompt e envie para receber a resposta da LLM.

## Observações
- O LM Studio deve estar rodando e acessível para que o backend consiga obter respostas da LLM.
- O projeto é modular e pode ser expandido para outras integrações.

---
Desenvolvido para facilitar a interação com LLMs locais via uma interface web simples.
