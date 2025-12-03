"""
Compatibility patch for CrewAI 0.11.2 with LangChain 1.0.8 on Python 3.14.
This patches missing langchain modules.
"""
import sys
from types import ModuleType

def create_agents_agent_shim():
    """Create a shim module for langchain.agents.agent."""
    try:
        from langchain_core.runnables import Runnable
        class RunnableAgent(Runnable):
            """Compatibility shim for RunnableAgent."""
            pass
    except ImportError:
        class RunnableAgent:
            """Compatibility shim for RunnableAgent."""
            pass
    
    # Create ExceptionTool shim
    try:
        from langchain_core.tools import Tool
        class ExceptionTool(Tool):
            """Compatibility shim for ExceptionTool."""
            pass
    except ImportError:
        class ExceptionTool:
            """Compatibility shim for ExceptionTool."""
            pass
    
    agent_module = ModuleType('langchain.agents.agent')
    agent_module.RunnableAgent = RunnableAgent
    agent_module.ExceptionTool = ExceptionTool
    agent_module.__all__ = ['RunnableAgent', 'ExceptionTool']
    return agent_module

def create_format_scratchpad_shim():
    """Create a shim for langchain.agents.format_scratchpad."""
    def format_log_to_str(messages):
        """Compatibility shim for format_log_to_str."""
        if isinstance(messages, list):
            return "\n".join(str(msg) for msg in messages)
        return str(messages)
    
    format_module = ModuleType('langchain.agents.format_scratchpad')
    format_module.format_log_to_str = format_log_to_str
    format_module.__all__ = ['format_log_to_str']
    return format_module

def create_output_parsers_shim():
    """Create a shim for langchain.agents.output_parsers."""
    class ReActSingleInputOutputParser:
        """Compatibility shim for ReActSingleInputOutputParser."""
        def parse(self, text):
            return text
    
    parser_module = ModuleType('langchain.agents.output_parsers')
    parser_module.ReActSingleInputOutputParser = ReActSingleInputOutputParser
    parser_module.__all__ = ['ReActSingleInputOutputParser']
    return parser_module

def create_memory_shim():
    """Create a shim for langchain.memory."""
    class ConversationSummaryMemory:
        """Compatibility shim for ConversationSummaryMemory."""
        def __init__(self, *args, **kwargs):
            pass
    
    memory_module = ModuleType('langchain.memory')
    memory_module.ConversationSummaryMemory = ConversationSummaryMemory
    memory_module.__all__ = ['ConversationSummaryMemory']
    return memory_module

def create_tools_render_shim():
    """Create a shim for langchain.tools.render."""
    def render_text_description(tools):
        """Compatibility shim for render_text_description."""
        if isinstance(tools, list):
            return "\n".join(str(tool) for tool in tools)
        return str(tools)
    
    render_module = ModuleType('langchain.tools.render')
    render_module.render_text_description = render_text_description
    render_module.__all__ = ['render_text_description']
    return render_module

def create_agents_tools_shim():
    """Create a shim for langchain.agents.tools."""
    class InvalidTool(Exception):
        """Compatibility shim for InvalidTool."""
        pass
    
    tools_module = ModuleType('langchain.agents.tools')
    tools_module.InvalidTool = InvalidTool
    tools_module.__all__ = ['InvalidTool']
    return tools_module

def create_callbacks_shim():
    """Create a shim for langchain.callbacks.manager."""
    class CallbackManagerForChainRun:
        """Compatibility shim for CallbackManagerForChainRun."""
        def __init__(self, *args, **kwargs):
            pass
    
    manager_module = ModuleType('langchain.callbacks.manager')
    manager_module.CallbackManagerForChainRun = CallbackManagerForChainRun
    manager_module.__all__ = ['CallbackManagerForChainRun']
    
    callbacks_module = ModuleType('langchain.callbacks')
    callbacks_module.manager = manager_module
    callbacks_module.__all__ = ['manager']
    
    return callbacks_module

def create_langchain_core_pydantic_v1_shim():
    """Create a shim for langchain_core.pydantic_v1."""
    try:
        from pydantic import root_validator, validator, field_validator
    except ImportError:
        def root_validator(*args, **kwargs):
            def decorator(func):
                return func
            return decorator
        
        def validator(*args, **kwargs):
            def decorator(func):
                return func
            return decorator
        
        def field_validator(*args, **kwargs):
            def decorator(func):
                return func
            return decorator
    
    pydantic_v1_module = ModuleType('langchain_core.pydantic_v1')
    pydantic_v1_module.root_validator = root_validator
    pydantic_v1_module.validator = validator
    pydantic_v1_module.field_validator = field_validator
    pydantic_v1_module.__all__ = ['root_validator', 'validator', 'field_validator']
    
    return pydantic_v1_module

def create_langchain_tools_structured_shim():
    """Create a shim for StructuredTool in langchain.tools."""
    try:
        from langchain_core.tools import StructuredTool
    except ImportError:
        try:
            from langchain.tools import BaseTool
            class StructuredTool(BaseTool):
                """Compatibility shim for StructuredTool."""
                pass
        except ImportError:
            class StructuredTool:
                """Compatibility shim for StructuredTool."""
                pass
    
    # Patch langchain.tools if it exists
    if 'langchain.tools' in sys.modules:
        langchain_tools = sys.modules['langchain.tools']
        if not hasattr(langchain_tools, 'StructuredTool'):
            langchain_tools.StructuredTool = StructuredTool
            if hasattr(langchain_tools, '__all__'):
                langchain_tools.__all__.append('StructuredTool')
    
    tools_module = ModuleType('langchain.tools.structured')
    tools_module.StructuredTool = StructuredTool
    tools_module.__all__ = ['StructuredTool']
    return tools_module

def patch_agents_module():
    """Patch langchain.agents to add missing AgentExecutor."""
    import langchain.agents
    if not hasattr(langchain.agents, 'AgentExecutor'):
        try:
            from langchain_core.runnables import Runnable
            class AgentExecutor(Runnable):
                """Compatibility shim for AgentExecutor."""
                def __init__(self, *args, **kwargs):
                    pass
                def invoke(self, *args, **kwargs):
                    return {}
        except ImportError:
            class AgentExecutor:
                """Compatibility shim for AgentExecutor."""
                def __init__(self, *args, **kwargs):
                    pass
                def invoke(self, *args, **kwargs):
                    return {}
        
        langchain.agents.AgentExecutor = AgentExecutor
        if hasattr(langchain.agents, '__all__'):
            langchain.agents.__all__.append('AgentExecutor')
        else:
            langchain.agents.__all__ = ['AgentExecutor']

def apply_patch():
    """Apply compatibility patches."""
    patches = [
        ('langchain.agents.agent', create_agents_agent_shim, 'agent'),
        ('langchain.agents.format_scratchpad', create_format_scratchpad_shim, 'format_scratchpad'),
        ('langchain.agents.output_parsers', create_output_parsers_shim, 'output_parsers'),
        ('langchain.agents.tools', create_agents_tools_shim, 'tools'),
        ('langchain.memory', create_memory_shim, 'memory'),
        ('langchain.tools.render', create_tools_render_shim, 'render'),
        ('langchain.callbacks', create_callbacks_shim, 'callbacks'),
        ('langchain_core.pydantic_v1', create_langchain_core_pydantic_v1_shim, 'pydantic_v1'),
        ('langchain.tools.structured', create_langchain_tools_structured_shim, 'structured'),
    ]
    
    for module_name, create_func, attr_name in patches:
        if module_name not in sys.modules:
            try:
                __import__(module_name)
            except ImportError:
                shim_module = create_func()
                sys.modules[module_name] = shim_module
                # Add to parent namespace
                parent_name = '.'.join(module_name.split('.')[:-1])
                if parent_name:
                    try:
                        parent = sys.modules[parent_name]
                        setattr(parent, attr_name, shim_module)
                    except KeyError:
                        pass
    
    # Special patch for langchain.agents module
    patch_agents_module()
    
    # Ensure callbacks.manager is accessible
    if 'langchain.callbacks.manager' not in sys.modules:
        try:
            callbacks = sys.modules.get('langchain.callbacks')
            if callbacks and hasattr(callbacks, 'manager'):
                sys.modules['langchain.callbacks.manager'] = callbacks.manager
        except (KeyError, AttributeError):
            pass
    
    # Ensure langchain_core.pydantic_v1 is accessible
    if 'langchain_core.pydantic_v1' not in sys.modules:
        try:
            langchain_core = sys.modules.get('langchain_core')
            if langchain_core:
                pydantic_v1_shim = sys.modules.get('langchain_core.pydantic_v1')
                if pydantic_v1_shim:
                    setattr(langchain_core, 'pydantic_v1', pydantic_v1_shim)
        except (KeyError, AttributeError):
            pass

# Apply patch immediately when imported - must happen before any langchain imports
apply_patch()

# Patch StructuredTool in langchain.tools before it's imported
def patch_structured_tool():
    """Patch StructuredTool into langchain.tools namespace."""
    try:
        from langchain_core.tools import StructuredTool
        
        # Ensure langchain.tools exists
        if 'langchain' not in sys.modules:
            import langchain
        if 'langchain.tools' not in sys.modules:
            langchain_tools = ModuleType('langchain.tools')
            sys.modules['langchain.tools'] = langchain_tools
            if hasattr(sys.modules.get('langchain', None), '__all__'):
                sys.modules['langchain'].__all__.append('tools')
        else:
            langchain_tools = sys.modules['langchain.tools']
        
        # Add StructuredTool
        if not hasattr(langchain_tools, 'StructuredTool'):
            langchain_tools.StructuredTool = StructuredTool
            if hasattr(langchain_tools, '__all__'):
                langchain_tools.__all__.append('StructuredTool')
            else:
                langchain_tools.__all__ = ['StructuredTool']
    except Exception:
        pass

# Apply StructuredTool patch
patch_structured_tool()
