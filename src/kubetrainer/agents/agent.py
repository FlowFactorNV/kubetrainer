import os

from dotenv import load_dotenv
from google.adk.agents import LlmAgent

from .tools import *
from .prompts import *

dotenv_path = os.path.expanduser("~/.config/kubetrainer/env")
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path=dotenv_path)

root_agent = LlmAgent(
    name="root",
    model="gemini-2.5-flash",
    description="The KubeTrainer root agent.",
    instruction=ROOT_AGENT_PROMPT,
    sub_agents=[
        LlmAgent(
            name="state_setup_agent",
            model="gemini-2.5-flash",
            description="The agent that prompts the user to answer a number of questions to populate the session state.",
            instruction=STATE_SETUP_AGENT,
            tools=[end_session, set_cluster_name, set_verbosity, kubernetes_mcp_toolset]
        ),

        LlmAgent(
            name="scenario_generator_agent",
            model="gemini-2.5-pro",
            description="The agent that generates scenarios.",
            instruction=SCENARIO_GENERATOR_AGENT_PROMPT,
            tools=[choose_topic, generate_namespace_name, set_hint]
        ),

        LlmAgent(
            name="scenario_setup_agent",
            model="gemini-2.5-flash",
            description="The agents that sets up resources for the scenario in the supplied cluster.",
            instruction=SCENARIO_SETUP_AGENT_PROMPT,
            tools=[kubernetes_mcp_toolset]
        ),

        LlmAgent(
            name="scenario_validator_agent",
            model="gemini-2.5-pro",
            description="The agent that validates the scenario completion upon user indication.",
            instruction=SCENARIO_VALIDATOR_AGENT_PROMPT,
            tools=[kubernetes_mcp_toolset]
        ),

        LlmAgent(
            name="scenario_cleanup_agent",
            model="gemini-2.5-flash",
            description="The agent that cleans up resources created for the scenario.",
            instruction=SCENARIO_CLEANUP_AGENT_PROMPT,
            tools=[kubernetes_mcp_toolset, reset_hints]
        )
    ]
)
