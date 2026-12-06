+++
title = "IsItemSoulGem"
api_version = "101051"
category = "General"
+++

# IsItemSoulGem

Checks if the item at the specified slot in the bag is a soul gem of the specified type.

## Signature

```lua
IsItemSoulGem(soulGemType, bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| soulGemType | [SoulGemType|#SoulGemType] | The type of soul gem to check for. |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSoulGem | bool | True if the item is a soul gem of the specified type, otherwise false. |

## Example

```lua
local bagId = 0
local slotIndex = 1
local isFilled = IsItemSoulGem(SOUL_GEM_TYPE_FILLED, bagId, slotIndex)
