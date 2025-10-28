## 1. ReAct

---

ReAct is a design pattern used in Al agents that stands for Reasoning + Acting. It allows a language model (LLM) to interleave internal reasoning (Thought) with external actions (like tool use) in a structured, multi-step process.
Instead of generating an answer in one go, the model thinks step by step, deciding what it needs to do next and optionally calling tools (APls, calculators, web search, etc.) to help it.

```
Thought: I need to find the capital of France.
Action: search_tool
Action Input: "capital of France"
Observation: Paris
Thought: Now I need the population of Paris.
Action: search_tool
Action Input: "population of Paris"
Observation: 2.1 million
Thought: I now know the final answer.
Final Answer: Paris is the capital of France and has a population of ~2.1 million.
```
ReAct is useful for:
* ﻿﻿Multi-step problems
* ﻿﻿Tool-augmented tasks (web search, database lookup, etc.)

---

## 2. Agent & Agent Executor

---

### **Agent**              
### **AgentExecutor**
orchestrates the entire loop:
1. ﻿﻿﻿Sends inputs and previous messages to the agent
2. ﻿﻿﻿Gets the next action from agent
3. ﻿﻿﻿Executes that tool with provided input
4. ﻿﻿﻿Adds the tool's observation back into the history
5. ﻿﻿﻿Loops again with updated history until the agent says Final Answer .

---

## 3. Creating an Agent

---
```
agent = create_react_agent (
llm = llm,
tools = [search_tool],
prompt = prompt
)
```
---

## 4. Creating an Agent Executor

---

```
agent_executor = AgentExecutor (
agent = agent, 
tools = [search_tool], 
verbose = True
)
```
---