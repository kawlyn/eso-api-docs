+++
title = "AddChatContainerTab"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# AddChatContainerTab

Adds a new tab to the specified chat container.

## Signature

```lua
AddChatContainerTab(luaindex chatContainerIndex, string name, bool isCombatLog)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container to add the tab to. |
| name | string | The name of the new tab. |
| isCombatLog | bool | A boolean indicating if the tab is a combat log. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddChatContainerTab(container.id, "MyTab", true)
