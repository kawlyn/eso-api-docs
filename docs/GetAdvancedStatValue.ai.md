+++
title = "GetAdvancedStatValue"
api_version = "101051"
category = "General"
+++

# GetAdvancedStatValue

Retrieves the display format, flat value, and percent value for a specified advanced stat type.

## Signature

```lua
GetAdvancedStatValue([AdvancedStatDisplayType|#AdvancedStatDisplayType] statType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| statType | [AdvancedStatDisplayType|#AdvancedStatDisplayType] | The type of advanced stat to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayFormat | [AdvancedStatDisplayFormat|#AdvancedStatDisplayFormat] | The display format for the stat. |
| flatValue | integer:nilable | The flat value of the stat, or nil if not applicable. |
| percentValue | number:nilable | The percent value of the stat, or nil if not applicable. |

## Example

```lua
local _, flatValue, percentValue = GetAdvancedStatValue(ADVANCED_STAT_DISPLAY_TYPE_MAGICKA)
