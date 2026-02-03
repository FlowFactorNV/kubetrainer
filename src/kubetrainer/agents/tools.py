import re
import random

from google.adk.tools import ToolContext, McpToolset
from google.adk.tools.mcp_tool import SseConnectionParams

def end_session():
    """
    Exits the process with code 0, hence ending the current session.
    """
    exit(0)

def set_hint(hint: str, tool_context: ToolContext) -> str:
    """
    Saves a hint in the state.
    """
    i = 0
    while tool_context.state.get(f"hint_{i}") is not None:
        i += 1
    tool_context.state[f"hint_{i}"] = hint
    return "Hint updated."

def reset_hints(tool_context: ToolContext) -> str:
    """
    Clears all hints from the state.
    """
    keys = [key for key in tool_context.state.to_dict().keys() if key.startswith("hint_")]
    for key in keys:
        # Cannot use del, because __delitem__ is not defined in State
        tool_context.state[key] = None
    return "Hints cleared."

def set_verbosity(is_verbose: bool, tool_context: ToolContext) -> str:
    """"
    Saves the user's verbosity preference in the state.
    """
    tool_context.state["is_verbose"] = is_verbose
    return "Verbosity updated."

def set_cluster_name(cluster_name: str, tool_context: ToolContext) -> str:
    """
    Saves the current cluster's name in the state.
    """
    tool_context.state["cluster_name"] = cluster_name
    return "Cluster name updated."

def generate_namespace_name(topic: str) -> str:
    """
    Generates a Kubernetes namespace based on the provided topic.

    Kubernetes namespace names must follow the DNS label standard. This means the following constraints:
    - at most 63 characters
    - only lowercase alphanumeric characters or '-'
    - start with an alphabetic character
    - end with an alphanumeric character
    See https://kubernetes.io/docs/concepts/overview/working-with-objects/names/#dns-label-names
    """
    prefix = "kubetrainer-"
    postfix = "-" + str(random.randint(1000, 9999))
    length = 63 - len(prefix) + len(postfix)
    return prefix + re.sub(r'[^a-zA-Z0-9]+', '-', topic.lower().strip("-")[:length]) + postfix

def choose_topic() -> str:
    """
    Chooses a CKA topic based on the weighted set of topics.
    """
    topics = {
        "Storage": 0.1,
        "Troubleshooting": 0.3,
        "Workloads & Scheduling": 0.15,
        "Cluster Architecture, Installation & Configuration": 0.25,
        "Services & Networking": 0.2,
    }
    return random.choices(list(topics.keys()), weights=list(topics.values()), k=1)[0]

kubernetes_mcp_toolset = McpToolset(
    connection_params=SseConnectionParams(
        url="http://localhost:8001/sse"
    )
)
