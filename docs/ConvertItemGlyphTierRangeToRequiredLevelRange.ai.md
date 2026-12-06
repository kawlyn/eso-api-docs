+++
title = "ConvertItemGlyphTierRangeToRequiredLevelRange"
api_version = "101051"
category = "General"
+++

# ConvertItemGlyphTierRangeToRequiredLevelRange

Converts a glyph tier level range to a required character level range, optionally using Champion Points.

## Signature

```lua
ConvertItemGlyphTierRangeToRequiredLevelRange(*bool* _isChampionRank_, *integer:nilable* _minTierLevel_, *integer:nilable* _maxTierLevel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isChampionRank | bool | Determines if the input levels refer to Champion Points or Character Levels. |
| minTierLevel | integer:nilable | The minimum tier level to convert. |
| maxTierLevel | integer:nilable | The maximum tier level to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minRequiredLevel | integer | The converted minimum required level. |
| maxRequiredLevel | integer | The converted maximum required level. |

## Example

```lua
local isChampionRank = false
local minLevel = 1
local maxLevel = 50
local minRequiredLevel, maxRequiredLevel = ConvertItemGlyphTierRangeToRequiredLevelRange(isChampionRank, minLevel, maxLevel)
