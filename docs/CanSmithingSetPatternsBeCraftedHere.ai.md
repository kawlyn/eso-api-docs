+++
title = "CanSmithingSetPatternsBeCraftedHere"
api_version = "101051"
category = "General"
+++

# CanSmithingSetPatternsBeCraftedHere

Checks if set patterns can be crafted at the current smithing station.

## Signature

```lua
CanSmithingSetPatternsBeCraftedHere()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeCrafted | bool | True if set patterns can be crafted at the current station; otherwise, false. |

## Example

```lua
if CanSmithingSetPatternsBeCraftedHere() then
    -- Logic to craft set weapons or armor
end
