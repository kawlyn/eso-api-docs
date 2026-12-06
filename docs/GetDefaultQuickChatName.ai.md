+++
title = "GetDefaultQuickChatName"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetDefaultQuickChatName

Returns the name of a default quick chat entry.

## Signature

```lua
GetDefaultQuickChatName(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the quick chat entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the default quick chat entry. |

## Example

```lua
local quickChatIndex = 1
if IsDefaultQuickChat(quickChatIndex) then
    local name = GetDefaultQuickChatName(quickChatIndex)
end
