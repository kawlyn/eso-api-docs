+++
title = "GetSmithingPatternMaterialItemInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingPatternMaterialItemInfo

Retrieves item information for a specific material slot within a smithing pattern.

## Signature

```lua
GetSmithingPatternMaterialItemInfo(luaindex patternIndex, luaindex materialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the smithing pattern. |
| materialIndex | luaindex | The index of the material slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The name of the material item. |
| icon | textureName | The icon path for the material item. |
| stack | integer | The stack size of the material item. |
| sellPrice | integer | The sell price of the material item. |
| meetsUsageRequirement | bool | True if the material meets the usage requirement. |
| equipType | [EquipType|#EquipType] | The type of equipment the material creates. |
| itemStyleId | integer | The ID of the item style. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the material item. |
| itemInstanceId | integer | The unique instance ID of the material item. |
| skillRequirement | integer | The skill level required to use the material. |
| createsItemOfLevel | integer | The item level created by the material. |
| isChampionPoint | bool | True if the material is a champion point item. |

## Example

```lua
local patternIndex = 1
local materialOverride = 0
local materialQuantityOverride = select(3, GetSmithingPatternMaterialItemInfo(patternIndex, materialOverride))
