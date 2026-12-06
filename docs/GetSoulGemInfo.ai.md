+++
title = "GetSoulGemInfo"
api_version = "101051"
category = "General"
+++

# GetSoulGemInfo

Retrieves information about a soul gem based on the specified type and target level.

## Signature

```lua
GetSoulGemInfo(*[SoulGemType|#SoulGemType]* _soulGemType_, *integer* _targetLevel_, *bool* _onlyInInventory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| soulGemType | [SoulGemType|#SoulGemType] | The type of soul gem to query. |
| targetLevel | integer | The level of the target entity. |
| onlyInInventory | bool | Whether to check only the inventory. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the soul gem. |
| icon | textureName | The icon texture of the soul gem. |
| stackCount | integer | The number of soul gems available. |
| quality | [ItemQuality|#ItemQuality] | The quality level of the soul gem. |

## Example

```lua
local _, soulGemIcon, soulGemStackCount, soulGemQuality = GetSoulGemInfo(SOUL_GEM_TYPE_FILLED, level)
