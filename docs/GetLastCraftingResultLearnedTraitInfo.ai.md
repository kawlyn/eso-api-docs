+++
title = "GetLastCraftingResultLearnedTraitInfo"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultLearnedTraitInfo

Retrieves information about a specific learned trait from the last crafting result.

## Signature

```lua
GetLastCraftingResultLearnedTraitInfo(luaindex resultIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resultIndex | luaindex | Index of the learned trait result to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitName | string | Name of the trait. |
| itemName | string | Name of the item. |
| icon | textureName | Icon of the item. |
| sellPrice | integer | Sell price of the item. |
| meetsUsageRequirement | bool | Whether the item meets usage requirements. |
| equipType | [EquipType|#EquipType] | Type of equipment. |
| itemStyleId | integer | ID of the item style. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality of the item. |

## Example

```lua
local numLearnedTraits = 5
for i = 1, numLearnedTraits do
    local traitName, itemName, icon, sellPrice, meetsUsageRequirement, equipType, itemStyle, displayQuality = GetLastCraftingResultLearnedTraitInfo(i)
end
