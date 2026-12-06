+++
title = "GetNumChatContainerTabs"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetNumChatContainerTabs

Returns the number of tabs in the specified chat container.

## Signature

```lua
GetNumChatContainerTabs(*luaindex* _chatContainerIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numContainerTabs | integer | The number of tabs in the specified chat container. |

## Example

```lua
local numTabs = GetNumChatContainerTabs(1)
for i = 1, numTabs do
    print("Tab " .. i .. " exists")
end
