+++
title = "GetSoulGemItemInfo"
api_version = "101051"
category = "General"
+++

# GetSoulGemItemInfo

Returns the tier and soul gem type for the item at the specified bag and slot index.

## Signature

```lua
GetSoulGemItemInfo(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tier | integer | The tier of the soul gem. |
| soulGemType | [SoulGemType|#SoulGemType] | The type of the soul gem. |

## Example

```lua
local tier, type = GetSoulGemItemInfo(BAG_BACKPACK, 1)
