import requests 
from dataclasess import dataclass
from langchain.agents import create_agent
from langchain.tools import tool,ToolRuntime
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langchain_ollama import ChatOllama

@dataclass
class Context:
    user_id:str

@dataclass
class ResponseFormat:
    summary: str
    temperature_celsius: float
    temperature_fahrenheit: float
    humidity: float
    
@tool('locate_user',description="look up user's user city based on the context")
def locate_user(runtime: ToolRuntime[Context]):
    match runtime.context.user_id:
        case 'ABC123':
            return 'Hanoi'
        case 'XYZ45':
            return 'London'
        case 'AFE45':
            return 'Paris'
        case _:
            return 'Unknown'\

checkpointer = InMemorySaver()
llm = ChatOllama(
    model="gemma4:latest",
    base_url="http://192.168.100.242:11434",  # or your Ollama server URL
)
     
agent1 = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=(
        "You are a helpful weather assistant who always cracks jokes "
        "and is humorous while remaining helpful."
    ),
    context_schema= Context,
    response = ResponseFormat,
    checkpointer = checkpointer
)
coonfig = {'configurable':{'thread_id':1}}
respsone = agent1.invoke({
    'messages':[
        {'role':'user',
        'content':'Whats the weather like ?'}
    ],
    config = config,
    context =Context(user_id='ABC123')
})
print(response['messages'][-1].content)