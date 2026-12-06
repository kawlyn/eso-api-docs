+++
title = "GetNumHistoryLines"
api_version = "101051"
category = "General"
+++

# GetNumHistoryLines

Returns the number of history lines in the buffer.

## Signature

```lua
function GetNumHistoryLines()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLines | integer | The number of history lines in the buffer. |

## Example

```lua
local count = self.currentBuffer:GetNumHistoryLines()
