
import json
import time

from groq import Groq

from config import (
    GROQ_API_KEY,
    MODEL_NAME,
    MAX_TOKENS,
    TEMPERATURE,
    MAX_TOOL_CALLS,
    validate_config
)

from tools.knowledge_search import knowledge_search
from tools.web_search import web_search
from tools.calculator import calculate
from metrics.monitor import MetricsMonitor


class EnterpriseAssistant:
    """Groq-powered enterprise knowledge assistant."""

    def __init__(self):
        validate_config()

        self.client = Groq(api_key=GROQ_API_KEY)
        self.metrics = MetricsMonitor()

        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "knowledge_search",
                    "description": (
                        "Search internal company policies, HR information, "
                        "IT guidelines and other enterprise documents."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Employee's search question."
                            }
                        },
                        "required": ["query"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "web_search",
                    "description": (
                        "Search the public web for external information."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Web search query."
                            }
                        },
                        "required": ["query"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "calculate",
                    "description": (
                        "Perform mathematical calculations safely."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "expression": {
                                "type": "string",
                                "description": "Mathematical expression."
                            }
                        },
                        "required": ["expression"]
                    }
                }
            }
        ]

        self.tool_functions = {
            "knowledge_search": knowledge_search,
            "web_search": web_search,
            "calculate": calculate
        }

    def execute_tool(self, tool_name, arguments):
        """Execute a requested tool."""

        if tool_name not in self.tool_functions:
            return {
                "success": False,
                "error": f"Unknown tool: {tool_name}"
            }

        try:
            function = self.tool_functions[tool_name]
            return function(**arguments)

        except Exception as error:
            return {
                "success": False,
                "error": str(error)
            }

    def ask(self, question):
        """Process an employee question using Groq and tools."""

        if not question or not question.strip():
            return "Please enter a valid question."

        messages = [
            {
    "role": "system",
    "content": (
        "You are a reliable enterprise knowledge assistant. "
        "Follow these rules strictly: "
        "1. Use knowledge_search for internal company policies. "
        "2. Answer policy questions ONLY using information "
        "explicitly present in the retrieved documents. "
        "3. Never invent eligibility rules, procedures, "
        "security requirements, benefits, or company policies. "
        "4. If information is missing, clearly say it is "
        "not specified in the available knowledge base. "
        "5. Use web_search only for external information. "
        "6. Clearly distinguish internal sources from external sources. "
        "7. Use calculate for mathematical operations. "
        "8. Never claim a tool succeeded unless it returned success. "
        "9. Give concise, accurate, evidence-based answers."
    )
},
            {
                "role": "user",
                "content": question
            }
        ]

        total_tool_calls = 0
        max_iterations = MAX_TOOL_CALLS + 2

        print("\nProcessing your question...")
        print("=" * 55)

        for iteration in range(max_iterations):

            start_time = time.perf_counter()

            try:
                response = self.client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=messages,
                    tools=self.tools,
                    tool_choice="auto",
                    max_tokens=MAX_TOKENS,
                    temperature=TEMPERATURE
                )

                latency = time.perf_counter() - start_time

                usage = response.usage

                input_tokens = usage.prompt_tokens if usage else 0
                output_tokens = usage.completion_tokens if usage else 0

                message = response.choices[0].message
                tool_calls = message.tool_calls or []

                cached_tokens = 0

                if usage and usage.prompt_tokens_details:
                    cached_tokens = (
                        usage.prompt_tokens_details.cached_tokens or 0
                    )

                self.metrics.record_request(
                    input_tokens=input_tokens,
                    output_tokens=output_tokens,
                    latency=latency,
                    tool_calls=len(tool_calls),
                    estimated_cost=(
    input_tokens * 0.17 + output_tokens * 0.36
) / 1_000_000,
                    cached_tokens=cached_tokens
                )

                if not tool_calls:
                    return message.content or "No response was generated."

                messages.append({
                    "role": "assistant",
                    "content": message.content,
                    "tool_calls": [
                        tool_call.model_dump()
                        for tool_call in tool_calls
                    ]
                })

                for tool_call in tool_calls:

                    if total_tool_calls >= MAX_TOOL_CALLS:
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": json.dumps({
                                "success": False,
                                "error": "Maximum tool-call limit reached."
                            })
                        })
                        continue

                    tool_name = tool_call.function.name

                    try:
                        arguments = json.loads(
                            tool_call.function.arguments
                        )

                        print(f"\nExecuting tool: {tool_name}")

                        result = self.execute_tool(
                            tool_name,
                            arguments
                        )

                    except (json.JSONDecodeError, TypeError) as error:
                        result = {
                            "success": False,
                            "error": f"Invalid tool arguments: {error}"
                        }

                    total_tool_calls += 1

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(
                            result,
                            ensure_ascii=False
                        )
                    })

            except Exception as error:
                latency = time.perf_counter() - start_time

                self.metrics.record_request(
                    input_tokens=0,
                    output_tokens=0,
                    latency=latency,
                    tool_calls=0,
                    estimated_cost=0.0,
                    error=True
                )

                return f"An error occurred while processing your request: {error}"

        return (
            "The assistant reached its processing limit. "
            "Please try a simpler question."
        )

    def get_metrics(self):
        """Return current usage and performance metrics."""
        return self.metrics.get_summary()


if __name__ == "__main__":

    assistant = EnterpriseAssistant()

    print("=" * 55)
    print("       GROQ ENTERPRISE KNOWLEDGE ASSISTANT")
    print("=" * 55)

    print("\nAssistant is ready!")
    print("Ask questions about company policies or other topics.")
    print("Type 'metrics' to view usage statistics.")
    print("Type 'exit' to close the application.")

    while True:

        question = input("\nEmployee: ").strip()

        if question.lower() == "exit":
            print("\nThank you for using the Enterprise Assistant!")
            break

        if question.lower() == "metrics":
            print(json.dumps(assistant.get_metrics(), indent=4))
            continue

        answer = assistant.ask(question)

        print("\nAssistant:")
        print(answer)
