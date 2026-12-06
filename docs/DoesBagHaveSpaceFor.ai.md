+++
title = "DoesBagHaveSpaceFor"
api_version = "101051"
category = "General"
+++

# DoesBagHaveSpaceFor

Checks if there is enough space in a destination bag to move an item from a source bag.

## Signature

```lua
DoesBagHaveSpaceFor(*[Bag|#Bag]* _destinationBagId_, *[Bag|#Bag]* _sourceBagId_, *integer* _sourceSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| destinationBagId | [Bag|#Bag] | The bag ID where the item will be moved to. |
| sourceBagId | [Bag|#Bag] | The bag ID where the item is currently located. |
| sourceSlotIndex | integer | The index of the slot containing the item to be moved. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSpace | bool | True if there is space in the destination bag, false otherwise. |

## Example

```lua
local sourceSlotIndex = 1
if not DoesBagHaveSpaceFor(BAG_BACKPACK, BAG_GUILDBANK, sourceSlotIndex) then
    print("Not enough space in guild bank.")
end
