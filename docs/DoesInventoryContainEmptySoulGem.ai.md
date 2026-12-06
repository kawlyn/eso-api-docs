+++
title = "DoesInventoryContainEmptySoulGem"
api_version = "101051"
category = "General"
+++

# DoesInventoryContainEmptySoulGem

Checks whether the player's inventory contains an empty soul gem.

## Signature

```lua
DoesInventoryContainEmptySoulGem()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasEmptyGem | bool | True if an empty soul gem is found in the inventory, otherwise false. |

## Example

```lua
if IsSlotSoulTrap(slotNum) and not DoesInventoryContainEmptySoulGem() then
    soulGemFailure = true
end
