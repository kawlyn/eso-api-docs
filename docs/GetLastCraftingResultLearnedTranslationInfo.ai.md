+++
title = "GetLastCraftingResultLearnedTranslationInfo"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultLearnedTranslationInfo

Retrieves information about a learned translation from the last crafting result.

## Signature

```lua
GetLastCraftingResultLearnedTranslationInfo(*luaindex* _resultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resultIndex | luaindex | Index of the translation to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| translationName | string | Name of the translation. |
| itemName | string | Name of the item. |
| icon | textureName | Icon of the item. |
| sellPrice | integer | Sell price of the item. |
| meetsUsageRequirement | bool | Whether the item meets usage requirements. |
| equipType | [EquipType|#EquipType] | Type of equipment. |
| itemStyleId | integer | ID of the item style. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality of the item. |

## Example

```lua
local numTranslation = GetNumLastCraftingResultLearnedTranslations()
for i = 1, numTranslation do
    local translationName, itemName, icon, _, _, _, _, displayQuality = GetLastCraftingResultLearnedTranslationInfo(i)
end
