+++
title = "GetDefaultQuickChatMessage"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetDefaultQuickChatMessage

Returns the default message string associated with a specific quick chat index.

## Signature

```lua
GetDefaultQuickChatMessage(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the quick chat entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| message | string | The default message string for the quick chat index. |

## Example

```lua
local index = 1
local message = GetDefaultQuickChatMessage(index)
print(message)
