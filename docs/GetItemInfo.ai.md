+++
title = "GetItemInfo"
api_version = "101051"
category = "General"
+++

# GetItemInfo

Returns item information for the specified slot in the specified bag.

## Signature

```lua
GetItemInfo(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | Texture name of the item icon. |
| stack | integer | Stack count. |
| sellPrice | integer | Sell price of the item. |
| meetsUsageRequirement | bool | Boolean indicating if the item meets usage requirements. |
| locked | bool | Boolean indicating if the item is locked. |
| equipType | [EquipType|#EquipType] | Equip type of the item. |
| itemStyleId | integer | ID of the item style. |
| functionalQuality | [ItemQuality|#ItemQuality] | Quality of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality of the item. |

## Example

```lua
local icon, stack, sellPrice, meetsUsageRequirement, locked, equipType, itemStyleId, functionalQuality, displayQuality = GetItemInfo(bagId, slotIndex)
