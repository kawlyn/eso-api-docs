+++
title = "GetNumVisibleLines"
api_version = "101051"
category = "General"
+++

# GetNumVisibleLines

Returns the number of visible lines in the buffer.

## Signature

```lua
GetNumVisibleLines()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLines | integer | The number of visible lines. |

## Example

```lua
local visible = self.currentBuffer:GetNumVisibleLines()
