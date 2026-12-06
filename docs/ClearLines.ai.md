+++
title = "ClearLines"
api_version = "101051"
category = "General"
+++

# ClearLines

Clears all lines from the tooltip control.

## Signature

```lua
ClearLines()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltipControl = ZO_Tooltip:New("MyTooltip")
tooltipControl:AddLine("This is a line")
tooltipControl:ClearLines()  -- Clears the line added above
