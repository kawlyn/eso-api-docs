+++
title = "CanSmithingApparelPatternsBeCraftedHere"
api_version = "101051"
category = "General"
+++

# CanSmithingApparelPatternsBeCraftedHere

Checks whether the player can craft armor patterns at the current crafting station.

## Signature

```lua
CanSmithingApparelPatternsBeCraftedHere()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeCrafted | bool | `true` if armor patterns can be crafted at the current station, otherwise `false`. |

## Example

```lua
if CanSmithingApparelPatternsBeCraftedHere() then
    -- Enable crafting UI for armor
end
