+++
title = "SetMaxLineCount"
api_version = "101051"
category = "General"
+++

# SetMaxLineCount

Sets the maximum number of lines a control can display.

## Signature

```lua
SetMaxLineCount(integer maxLineCount)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| maxLineCount | integer | The maximum number of lines allowed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local maxLines = 5
label:SetMaxLineCount(maxLines)
