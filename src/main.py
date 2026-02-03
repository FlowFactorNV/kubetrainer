import uuid
import random
import asyncio
import logging
import argparse
import warnings

from google.adk.runners import Runner
from google.genai.types import Content, Part
from google.adk.sessions import InMemorySessionService

from kubetrainer.agents.agent import root_agent
from util import *

async def spinner(stop_event: asyncio.Event, message="Thinking"):
    symbols = "|/-\\"
    i = 0
    while not stop_event.is_set():
        print(f"\r{ANSI_CODES["ITALIC"]}{ANSI_CODES["YELLOW"]}{message}{ANSI_CODES["RESET"]} {symbols[i % len(symbols)]}", end="", flush=True)
        i += 1
        try:
            await asyncio.sleep(0.1)
        except asyncio.CancelledError:
            break
    print("\r" + " " * (len(message) + 2) + "\r", end="", flush=True)



async def run():
    parser = argparse.ArgumentParser(
        prog="kubetrainer",
        description="KubeTrainer - LLM-assisted CKA prep"
    )

    parser.add_argument("--verbose",
                        dest="verbose",
                        action="store_const",
                        const=True,
                        help="Enable verbose mode. If neither --verbose nor --no-verbose is specified, the agent will "
                             "ask you if you want to enable verbose mode.")

    parser.add_argument("--no-verbose",
                        dest="verbose",
                        action="store_const",
                        const=False,
                        help="Disable verbose mode. If neither --verbose nor --no-verbose is specified, the agent will "
                             "ask you if you want to enable verbose mode.")

    parser.add_argument("--skip-cluster-check",
                        dest="skip_cluster_check",
                        action="store_true",
                        help="Skip the cluster check prompt.")

    args = parser.parse_args()


    initial_state = {
        "is_verbose": args.verbose,
        "skip_cluster_check": args.skip_cluster_check
    }

    user_id = str(uuid.uuid4())
    session_id = str(uuid.uuid4())

    logging.basicConfig(level=logging.CRITICAL)

    # Initializing Runner and session
    runner = Runner(
        app_name="kubetrainer",
        agent=root_agent,
        # Or DatabaseSessionService() or VertexAiSessionService()
        session_service=InMemorySessionService()
    )

    session = await runner.session_service.create_session(
        app_name="kubetrainer",
        user_id=user_id,
        session_id=session_id,
        state=initial_state
    )

    print(ANSI_CODES["BLUE"]  + "Welcome to KubeTrainer!" + ANSI_CODES["RESET"])

    i = 0
    while True:
        print()

        if i == 0:
            message = Content(parts=[Part(text="Hello!")], role="user")
        else:
            try:
                user_input = input(f"{ANSI_CODES["BOLD"]}[{i}] {ANSI_CODES["RESET"]}").strip()
            except EOFError as error:
                logging.error(error)
                break

            if user_input.startswith("/"):
                print(handle_command(user_input, session))
                continue
            else:
                message = Content(parts=[Part(text=user_input)], role="user")


        stop_spinner = asyncio.Event()
        spinner_task = asyncio.create_task(spinner(stop_spinner, random.choice(LOADING_MESSAGES)))

        events = runner.run_async(user_id=user_id, session_id=session_id, new_message=message)

        try:
            async for event in events:
                if event.is_final_response() and event.content and event.content.parts:
                    stop_spinner.set()
                    await spinner_task
                    print(ANSI_CODES["BLUE"]  + event.content.parts[0].text + ANSI_CODES["RESET"])
        finally:
            stop_spinner.set()
            if not spinner_task.done():
                spinner_task.cancel()

        i += 1

def main():
    warnings.filterwarnings("ignore", message=r".*\[EXPERIMENTAL\].*")
    asyncio.run(run())

if __name__ == "__main__":
    main()
