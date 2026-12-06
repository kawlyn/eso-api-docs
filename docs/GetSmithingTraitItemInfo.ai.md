+++
title = "GetSmithingTraitItemInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingTraitItemInfo

Retrieves information about a smithing trait item, including its name, icon, price, and quality.

## Signature

```lua
GetSmithingTraitItemInfo(*luaindex* _traitItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| traitItemIndex | luaindex | The index of the smithing trait item to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitType | [ItemTraitType|#ItemTraitType]:nilable | The type of the trait. |
| itemName | string | The name of the item. |
| icon | textureName | The icon texture of the item. |
| sellPrice | integer | The sell price of the item. |
| meetsUsageRequirement | bool | Whether the player meets the usage requirement. |
| itemStyleId | integer | The ID of the item style. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the item. |

## Example

```lua
local traitIndex = 1
local _, name, icon, sellPrice, meetsUsageRequirement, itemStyle, quality = GetSmithingTraitItemInfo(traitIndex)
