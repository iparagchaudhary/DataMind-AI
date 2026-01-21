from langgraph.prebuilt import create_react_agent

from ai.llms import get_openai_model


def get_document_agent(model=None, checkpointer=None):
    from ai.tools import document_tools
    
    llm_model = get_openai_model(model=model)

    agent = create_react_agent(
        model=llm_model,  
        tools=document_tools,  
        prompt="You are a helpful assistant in managing a user's documents within this app.",
        checkpointer=checkpointer,
        name="document-assistant"
    )
    return agent


def get_document_agent_simple(model=None, checkpointer=None):
    """
    Document agent without permission checks (for testing/development)
    Use this if you're having SSL issues with Permit.io
    """
    from ai.tools.documents_simple import simple_document_tools
    
    llm_model = get_openai_model(model=model)

    agent = create_react_agent(
        model=llm_model,  
        tools=simple_document_tools,  
        prompt="You are a helpful assistant in managing a user's documents within this app.",
        checkpointer=checkpointer,
        name="document-assistant-simple"
    )
    return agent


def get_movie_discovery_agent(model=None, checkpointer=None):
    from ai.tools import movie_discovery_tools
    
    llm_model = get_openai_model(model=model)

    agent = create_react_agent(
        model=llm_model,  
        tools=movie_discovery_tools,  
        prompt="You are a helpful assistant in finding and discovering information about movies.",
        checkpointer=checkpointer,
         name="movie-discovery-assistant"
    )
    return agent