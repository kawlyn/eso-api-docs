+++
title = "ResetChatContainerTabToDefault"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# ResetChatContainerTabToDefault

Resets a specific tab in a chat container to its default settings.

## Signature

```lua
ResetChatContainerTabToDefault(*luaindex* _chatContainerIndex_, *luaindex* _tabIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab to reset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ResetChatContainerTabToDefault(self.id, tabIndex)
