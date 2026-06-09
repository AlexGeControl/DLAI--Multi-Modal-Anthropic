---
concept: json-schema-tools
title: Tool Schemas (JSON Schema)
status: complete
aliases: [input_schema, tool definition, JSON schema tool]
tags: [concept, api, tools]
appears_in: ["[[07-tool-use]]"]
related: ["[[tool-use]]"]
---

# Tool Schemas (JSON Schema)

You describe each tool to the model with a **JSON Schema** so it knows the name, purpose, and arguments.

```python
{
    "name": "get_user",
    "description": "Look up a user by email, phone, or username.",
    "input_schema": {
        "type": "object",
        "properties": {
            "key":   {"type": "string", "enum": ["email", "phone", "username"]},
            "value": {"type": "string", "description": "the actual email/phone/username"},
        },
        "required": ["key", "value"],
    },
}
```

What the model leans on:
- **`description`** — how it decides *whether* and *when* to call the tool (write it well)
- **`properties`** + `enum` — the shape and allowed values of each argument
- **`required`** — which args it must supply

Collect your tool definitions in a list and pass `tools=[...]` to `messages.create`. The schema is the contract; [[tool-use]] is the round trip that uses it.

> [!tip] In one line
> Each tool is a JSON-Schema object (`name`, `description`, `input_schema`); the description is what the model reads to decide when to call it.
