+++
title = "CanSpecificSmithingItemSetPatternBeCraftedHere"
api_version = "101051"
category = "General"
+++

# CanSpecificSmithingItemSetPatternBeCraftedHere

Checks if a specific item set pattern can be crafted at the current station.

## Signature

```lua
CanSpecificSmithingItemSetPatternBeCraftedHere(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set pattern to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeCrafted | bool | True if the item set pattern can be crafted at the current station, false otherwise. |

## Example

```lua
if CanSpecificSmithingItemSetPatternBeCraftedHere(itemSetId) then
    -- Logic to proceed with crafting
end
