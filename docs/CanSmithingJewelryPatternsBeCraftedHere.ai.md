+++
title = "CanSmithingJewelryPatternsBeCraftedHere"
api_version = "101051"
category = "General"
+++

# CanSmithingJewelryPatternsBeCraftedHere

Determines whether jewelry patterns can be crafted at the current crafting station.

## Signature

```lua
CanSmithingJewelryPatternsBeCraftedHere()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeCrafted | bool | True if jewelry patterns can be crafted at the current station; otherwise, false. |

## Example

```lua
if CanSmithingJewelryPatternsBeCraftedHere() then
    -- Enable crafting UI for jewelry
end
