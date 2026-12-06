+++
title = "SetScrollPosition"
api_version = "101051"
category = "General"
+++

# SetScrollPosition

Sets the scroll position of a buffer or scroll container to a specific line number.

## Signature

```lua
SetScrollPosition(integer line)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| line | integer | The line number to scroll to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local buffer = GetChatWindowBuffer(1)
buffer:SetScrollPosition(10)
