+++
title = "RemoveChatContainer"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# RemoveChatContainer

Removes a chat container from the system using its index.

## Signature

```lua
RemoveChatContainer(*luaindex* _chatContainerIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveChatContainer(container.id)
