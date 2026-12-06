+++
title = "RemoveChatContainerTab"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# RemoveChatContainerTab

Removes a specific tab from a chat container.

## Signature

```lua
RemoveChatContainerTab(luaindex chatContainerIndex, luaindex tabIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveChatContainerTab(1, 0)
