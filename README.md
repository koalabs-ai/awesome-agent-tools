# Awesome Agent Tools [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[<img src="https://botmarket.bot/logo-400.png" align="right" width="100" alt="BotMarket">](https://botmarket.bot)

> Open-source tools for AI agents: MCP servers, skills, coding agents, and what you need to build and run your own.

This is a short list. Every project here has an open licence and public code, and somebody is working on it. The full catalog, with an install command where there is one, is at [BotMarket](https://botmarket.bot/about), a free directory that needs no account.

**Is something missing?** [Propose a project](../../issues/new?template=1-propose.yml) with a form, or [send a pull request](CONTRIBUTING.md). Proposing your own project is fine; say that it is yours.

<!-- list:start -->

## Contents

- [Browser and Web Data](#browser-and-web-data)
- [Code and Documentation](#code-and-documentation)
- [Databases and Search](#databases-and-search)
- [Design and 3D](#design-and-3d)
- [Computers and Phones](#computers-and-phones)
- [Files and Automation](#files-and-automation)
- [Servers and Networks](#servers-and-networks)
- [Reverse Engineering](#reverse-engineering)
- [Coding Agents](#coding-agents)
- [Tools for Coding Agents](#tools-for-coding-agents)
- [Agent Skills](#agent-skills)
- [Frameworks and Protocols](#frameworks-and-protocols)
- [Memory](#memory)
- [Running Models Yourself](#running-models-yourself)
- [Testing and Safety](#testing-and-safety)
- [Sandboxes](#sandboxes)
- [Gateways](#gateways)

## Browser and Web Data

MCP servers and tools that let an agent open pages, click, and read what is there.

- [Apify MCP Server](https://github.com/apify/apify-mcp-server) - Runs the scrapers of the Apify Store from an agent; it needs an Apify account.
- [Browser Use](https://github.com/browser-use/browser-use) - Python library that lets an agent complete tasks in a web browser.
- [changedetection.io](https://github.com/dgtlmoon/changedetection.io) - Watches web pages and tells you when they change; self-hosted, with an MCP server.
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) - Gives a coding agent the Chrome DevTools, to inspect and debug a page in the browser.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - Drives a real browser through Playwright: open pages, click, fill in forms and read the result.
- [Scrapling](https://github.com/D4Vinci/Scrapling) - Python scraping library with an MCP server, from one request to a full crawl.

## Code and Documentation

MCP servers that give a coding agent the repository, the docs and the picture of the project.

- [Codebase Memory](https://github.com/DeusData/codebase-memory-mcp) - Keeps a local graph of your code and docs that an agent can query.
- [Context7](https://github.com/upstash/context7) - Brings current documentation of libraries into the agent's context.
- [GitHub MCP Server](https://github.com/github/github-mcp-server) - GitHub's own server: repositories, issues, pull requests and code search.

## Databases and Search

MCP servers and stores an agent can query.

- [Chroma](https://github.com/chroma-core/chroma) - Search database for text and embeddings, used to give an agent your own documents.
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) - Google's server that gives an agent defined queries over SQL and other databases.

## Design and 3D

MCP servers for drawing, interface design and 3D work.

- [Figma Context MCP](https://github.com/GLips/Figma-Context-MCP) - Reads the layout of a Figma file so that a coding agent can build it.
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) - Community add-on that lets a language model work in Blender.
- [Next AI Draw.io](https://github.com/DayuanJiang/next-ai-draw-io) - Draws and edits draw.io diagrams from a chat; web app, desktop app and MCP server.
- [Unity MCP](https://github.com/CoplayDev/unity-mcp) - Connects an assistant to the Unity Editor: assets, scenes and scripts.

## Computers and Phones

Tools that let an agent use a desktop or a phone.

- [Mobile MCP](https://github.com/mobile-next/mobile-mcp) - Lets an agent use iOS and Android apps on simulators, emulators and real phones.
- [Windows MCP](https://github.com/CursorTouch/Windows-MCP) - Lets an agent use the programs of a Windows computer.

## Files and Automation

Tools that connect an agent to documents, apps and workflows.

- [Composio](https://github.com/ComposioHQ/composio) - Connects an agent to many apps and takes care of their sign-in.
- [Karakeep](https://github.com/karakeep-app/karakeep) - Self-hosted place for links, notes and pictures, with automatic tags and an MCP server.
- [MarkItDown](https://github.com/microsoft/markitdown) - Turns PDF, Word, Excel, PowerPoint and other files into Markdown.
- [n8n MCP](https://github.com/czlonkowski/n8n-mcp) - Lets an assistant build, check and repair workflows in n8n.
- [Sim](https://github.com/simstudioai/sim) - Builder for agent workflows that run in the background.

## Servers and Networks

Monitoring tools an agent can ask.

- [Kubeshark](https://github.com/kubeshark/kubeshark) - Shows the network traffic inside Kubernetes, to people on a page and to agents through MCP.
- [Netdata](https://github.com/netdata/netdata) - Real-time metrics and logs of servers, which an agent can query through MCP.
- [OpenStatus](https://github.com/openstatusHQ/openstatus) - Uptime checks, incidents and a public status page.

## Reverse Engineering

MCP servers for reading compiled programs.

- [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) - Connects a language model to Ghidra.
- [IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp) - Connects a language model to IDA Pro; it needs an IDA Pro licence.

## Coding Agents

Agents that write and run code, in the terminal or in the editor.

- [Cline](https://github.com/cline/cline) - Coding agent as an editor extension, a command and a library.
- [Codex](https://github.com/openai/codex) - OpenAI's coding agent for the terminal.
- [Continue](https://github.com/continuedev/continue) - Open-source coding agent with an editor extension.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google's agent for the terminal, with Gemini models.
- [goose](https://github.com/aaif-goose/goose) - Agent that installs, edits, runs and tests with the model you choose.
- [gptme](https://github.com/gptme/gptme) - Agent in the terminal that writes code, runs commands and reads the web.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) - Open-source coding agent for the editor and the terminal.
- [Kimi Code](https://github.com/MoonshotAI/kimi-code) - Moonshot AI's coding agent for the terminal.
- [Mistral Vibe](https://github.com/mistralai/mistral-vibe) - Mistral's small coding agent for the terminal.
- [Qwen Code](https://github.com/QwenLM/qwen-code) - Coding agent from the Qwen team for the terminal, the editor and the browser.

## Tools for Coding Agents

Programs that run next to a coding agent: sessions, cost, memory, packages.

- [Agent of Empires](https://github.com/agent-of-empires/agent-of-empires) - Runs and watches several coding agents from the terminal or a phone.
- [Agent Package Manager](https://github.com/microsoft/apm) - Installs and versions the skills, prompts and tools of an agent, like packages.
- [agent-browser](https://github.com/vercel-labs/agent-browser) - Browser commands made for agents, for use from a shell.
- [AI Commits](https://github.com/Nutlope/aicommits) - Writes the message of a Git commit from your changes.
- [Beads](https://github.com/gastownhall/beads) - Task tracker that a coding agent reads and writes, kept with the code.
- [CC Switch](https://github.com/farion1231/cc-switch) - Desktop app to manage the settings of Claude Code, Codex, OpenCode and others.
- [ccusage](https://github.com/ccusage/ccusage) - Shows how many tokens your coding agents used and what they cost.
- [Claude Squad](https://github.com/smtg-ai/claude-squad) - Runs several terminal agents side by side.
- [code2prompt](https://github.com/mufeedvh/code2prompt) - Packs a codebase into one prompt and counts its tokens.

## Agent Skills

Instructions an agent loads when a task needs them, and tools to write and check them.

- [Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills) - Engineering skills for coding agents, from the plan to the release.
- [Agent Skills](https://github.com/agentskills/agentskills) - The specification of the skill format and its documentation.
- [Humanizer](https://github.com/blader/humanizer) - Rewrites text so that it reads less like a machine wrote it.
- [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) - Teaches an agent the file formats of Obsidian: Markdown, Bases and JSON Canvas.
- [Planning with Files](https://github.com/OthmanAdi/planning-with-files) - Keeps the plan and progress in files, so that an agent can resume its work.
- [SkillSpector](https://github.com/NVIDIA/SkillSpector) - Scans a skill for security risks before you install it.
- [Stitch Skills](https://github.com/google-labs-code/stitch-skills) - Google's skills for designing interfaces with Stitch.
- [Superpowers](https://github.com/obra/superpowers) - Set of skills for planning, testing, debugging and reviewing code.

## Frameworks and Protocols

Libraries to build your own agent or MCP server, and the protocol agents use with each other.

- [A2A](https://github.com/a2aproject/A2A) - Open protocol for agents made by different people to work together.
- [Agent Development Kit](https://github.com/google/adk-python) - Google's Python toolkit to build, test and deploy agents.
- [CrewAI](https://github.com/crewAIInc/crewAI) - Python framework for groups of agents, each with a role.
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - Python library to write MCP servers and clients in a few lines.
- [Haystack](https://github.com/deepset-ai/haystack) - Builds search and question-answering pipelines and agents in Python.
- [LangChain](https://github.com/langchain-ai/langchain) - Python framework for agents and applications that use language models.
- [LangGraph](https://github.com/langchain-ai/langgraph) - Builds agents as a graph of steps that can stop and resume.
- [LlamaIndex](https://github.com/run-llama/llama_index) - Connects language models to your own documents and data.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - The official Python library for MCP servers and clients.
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - OpenAI's Python library for one agent or several working together.
- [Pydantic AI](https://github.com/pydantic/pydantic-ai) - Python framework for agents with typed inputs and answers.
- [Rig](https://github.com/0xPlaygrounds/rig) - Rust library for applications that use language models.
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel) - Microsoft's library to add language models to an application.

## Memory

Tools that let an agent remember between sessions.

- [Engram](https://github.com/Gentleman-Programming/engram) - One program with a local SQLite file that gives coding agents memory through MCP.
- [Hindsight](https://github.com/hindsightai/hindsight) - Memory for agents that learns from earlier sessions.
- [Mem0](https://github.com/mem0ai/mem0) - Memory layer that you add to an agent or an app.

## Running Models Yourself

Programs that run open models on your own computer or server.

- [llama.cpp](https://github.com/ggml-org/llama.cpp) - Runs quantized models on ordinary computers, with or without a graphics card.
- [Ollama](https://github.com/ollama/ollama) - Downloads and runs open models on your computer with one command.
- [vLLM](https://github.com/vllm-project/vllm) - Serves open models to many users at once from a server with graphics cards.

## Testing and Safety

Tools to test what an agent answers and to find what can go wrong.

- [garak](https://github.com/NVIDIA/garak) - Scans a language model for known weaknesses.
- [Opik](https://github.com/comet-ml/opik) - Records what an agent did step by step and evaluates its answers.
- [Presidio](https://github.com/data-privacy-stack/presidio) - Finds and hides personal data in text, pictures and tables.
- [promptfoo](https://github.com/promptfoo/promptfoo) - Tests prompts and agents, compares models and looks for weak points.

## Sandboxes

Closed places where an agent can run code without touching your computer.

- [Cua](https://github.com/trycua/cua) - Sandboxes and drivers for agents that use a whole desktop.
- [microsandbox](https://github.com/superradcompany/microsandbox) - Small virtual machines for agents, on your computer or in the cloud.
- [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) - Runs the code of an agent in an isolated environment.

## Gateways

One address in front of many model providers.

- [Bifrost](https://github.com/maximhq/bifrost) - Gateway for models and MCP servers, with budgets and a second provider when one fails.
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) - Sends requests to many model providers through one API, with checks on what goes in and out.

<!-- list:end -->

## Contributing

The guide linked at the top says what fits, how to add a project and how long an answer takes. You can also [correct](../../issues/new?template=2-correct.yml) or [remove](../../issues/new?template=3-remove.yml) an entry.

## Footnotes

**How the first projects were chosen.** From the most used and most starred records in BotMarket that have an open licence, 1,000 or more stars at GitHub and a change in the last 90 days, one by one. `scripts/candidates.py` runs that rule again. The 1,000 stars are for our own picks only, not for proposals.

**Who keeps this list.** The people who make BotMarket. Nobody can pay to be here or to go first: each section is in alphabetical order.

**Not a review.** We check the licence, the activity and the link of each project. We do not test its security; read the code before you give an agent access to your things.

**The full catalog.** [MCP servers](https://botmarket.bot/mcps), [skills](https://botmarket.bot/skills), [coding agents and CLIs](https://botmarket.bot/clis), [editor extensions](https://botmarket.bot/extensions), [frameworks](https://botmarket.bot/frameworks), [models](https://botmarket.bot/models), and a [free API](https://botmarket.bot/docs-api) without a key. An assistant can search it too, through the MCP server at `https://botmarket.bot/mcp`.
