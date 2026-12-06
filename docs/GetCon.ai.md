+++
title = "GetCon"
api_version = "101051"
category = "General"
+++

# GetCon

Returns a difficulty constant representing the relative difficulty between a specified level and the player's level.

## Signature

```lua
GetCon(integer otherLevel, integer:nilable playerLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| otherLevel | integer | The level of the other entity. |
| playerLevel | integer:nilable | The player's level. If nil, uses the player's current level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| con | [DifficultyCon](#DifficultyCon) | A difficulty constant representing the relative difficulty. |

## Example

```lua
local difficulty = GetCon(data.level)
