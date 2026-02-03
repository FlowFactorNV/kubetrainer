# KubeTrainer

KubeTrainer is a small Python program that helps you prepare for the Certified Kubernetes Administrator (CKA)
certification. The CKA exam is practice-based, which means that you get to complete tasks in a Kubernetes cluster 
instead of answering multiple-choice questions. Therefore, to pass the exam, you need hands-on experience. KubeTrainer
can create similar tasks for you in a supplied cluster, then verify your solution. It does this with the help of AI
agents that can interact with your cluster via Model Context Protocol (MCP).

## Getting started (macOS or Linux)

**You will need the following tools to run KubeTrainer:**

- Python 3.10 or higher
- `npx` - comes with Node.js
- A Kubernetes cluster where you don't mind creating and deleting resources – for a local cluster, 
[kind](https://kind.sigs.k8s.io/) is recommended
- A Google API key for Gemini (can be obtained from Google AI Studio)

### 1. Starting the Kubernetes MCP server

Start the MCP server and keep it running so long you use KubeTrainer:

```shell
npx kubernetes-mcp-server@latest --port 8001
```

The server makes use of your `~/.kube/config` file to establish a connection to your cluster. Make sure the default 
context is set to the cluster you want to work in (but KubeTrainer will also warn you). If you have kind and Docker
installed, you can create a local cluster from the project root with:

```shell
kind create cluster --config kind-config.yaml 
```

This will start a 3-node cluster as specified in `kind-config.yaml`.

### 2. Setting Google API key

Set your API key:

```shell
echo "GOOGLE_API_KEY=<your-api-key>" > ~/.config/kubetrainer/env
```

### 3. Installing KubeTrainer

From the project root, create a Python virtual environment:

```shell
python -m venv .venv
```

Then, activate it with:

```shell
source .venv/bin/activate
```

Install KubeTrainer with its dependencies:

```shell
pip install .
```

Now the `kubetrainer` command is available on the `$PATH` in your virtual environment.

## Development

If you want to interact with the ADK web interface, run `adk web kubetrainer` from the `src` directory.
