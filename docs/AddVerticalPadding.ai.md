+++
title = "AddVerticalPadding"
api_version = "101051"
category = "General"
+++

# AddVerticalPadding

Adds vertical spacing to a tooltip.

## Signature

```lua
AddVerticalPadding(number paddingY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| paddingY | number | Adds vertical spacing to the tooltip. Positive values increase spacing; negative values decrease spacing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = WINDOW_MANAGER:GetTopLevelControl()
tooltip:AddVerticalPadding(18)
tooltip:AddLine("Test Line")
