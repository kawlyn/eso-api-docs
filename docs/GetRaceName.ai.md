+++
title = "GetRaceName"
api_version = "101051"
category = "General"
+++

# GetRaceName

Returns the localized name of the race for the specified gender and race ID.

## Signature

```lua
GetRaceName(*[Gender|#Gender]* _gender_, *integer* _raceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | [Gender|#Gender] | The gender of the character. |
| raceId | integer | The ID of the race. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| raceName | string | The localized name of the race. |

## Example

```lua
local raceName = GetRaceName(GENDER_MALE, RACE_NORDIC)
