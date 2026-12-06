+++
title = "SetPendingSmithingItem"
api_version = "101051"
category = "General"
+++

# SetPendingSmithingItem

Sets the pending smithing item data for a tooltip control.

## Signature

```lua
SetPendingSmithingItem(luaindex patternIndex, luaindex materialIndex, integer materialQuantity, integer itemStyleId, luaindex traitIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | Index of the smithing pattern. |
| materialIndex | luaindex | Index of the material. |
| materialQuantity | integer | Quantity of the material. |
| itemStyleId | integer | ID of the item style. |
| traitIndex | luaindex | Index of the trait. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = GetControl(1, "ResultTooltip")
tooltip:SetPendingSmithingItem(1, 2, 5, 0, 3)
