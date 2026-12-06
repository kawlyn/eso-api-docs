+++
title = "GetAvARankName"
api_version = "101051"
category = "General"
+++

# GetAvARankName

Returns the localized name of the Alliance War rank for a specific gender and rank index.

## Signature

```lua
GetAvARankName(*[Gender|#Gender]* _gender_, *integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | Gender|#Gender | The gender of the character to determine the correct rank name phrasing. |
| rank | integer | The rank index to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankName | string | The localized rank name string. |

## Example

```lua
local rankName = GetAvARankName(GetUnitGender("player"), GetUnitAvARank("player"))
