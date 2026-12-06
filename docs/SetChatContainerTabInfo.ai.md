+++
title = "SetChatContainerTabInfo"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatContainerTabInfo

Updates the information for a specific tab within a chat container.

## Signature

```lua
SetChatContainerTabInfo(*luaindex* _chatContainerIndex_, *luaindex* _tabIndex_, *string* _name_, *bool* _isLocked_, *bool* _isInteractable_, *bool* _areTimestampsEnabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab within the container. |
| name | string | The name of the tab. |
| isLocked | bool | Whether the tab is locked. |
| isInteractable | bool | Whether the tab is interactable. |
| areTimestampsEnabled | bool | Whether timestamps are enabled for the tab. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local chatContainerIndex = 1
local tabIndex = 1
local name = "General"
local isLocked = false
local isInteractable = true
local areTimestampsEnabled = true

SetChatContainerTabInfo(chatContainerIndex, tabIndex, name, isLocked, isInteractable, areTimestampsEnabled)
