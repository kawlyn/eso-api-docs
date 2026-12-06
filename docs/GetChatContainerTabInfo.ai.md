+++
title = "GetChatContainerTabInfo"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatContainerTabInfo

Returns information about a specific tab within a chat container, including its name, lock state, interactivity, combat log status, and timestamp settings.

## Signature

```lua
GetChatContainerTabInfo(*luaindex* _chatContainerIndex_, *luaindex* _tabIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab within the container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the tab. |
| isLocked | bool | Whether the tab is locked. |
| isInteractable | bool | Whether the tab is interactable. |
| isCombatLog | bool | Whether the tab is a combat log. |
| areTimestampsEnabled | bool | Whether timestamps are enabled for the tab. |

## Example

```lua
local name, locked, interactable, isCombatLog, timestampsEnabled = GetChatContainerTabInfo(1, 1)
if locked then
    print("Tab is locked")
end
