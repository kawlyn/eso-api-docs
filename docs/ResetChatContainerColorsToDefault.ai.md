+++
title = "ResetChatContainerColorsToDefault"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# ResetChatContainerColorsToDefault

Restores the background color of a specific chat container to its default value.

## Signature

```lua
ResetChatContainerColorsToDefault(*luaindex* _chatContainerIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container to reset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local chatId = 1
ResetChatContainerColorsToDefault(chatId)
