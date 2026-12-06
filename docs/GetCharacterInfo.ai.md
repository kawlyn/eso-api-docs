+++
title = "GetCharacterInfo"
api_version = "101051"
category = "General"
+++

# GetCharacterInfo

Retrieves information about a character at a specific index.

## Signature

```lua
GetCharacterInfo(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the character. |
| gender | [Gender|#Gender] | The gender of the character. |
| level | integer | The level of the character. |
| classId | integer | The ID of the character's class. |
| raceId | integer | The ID of the character's race. |
| alliance | [Alliance|#Alliance] | The alliance of the character. |
| id | string | The unique ID of the character. |
| locationId | integer | The ID of the character's location. |

## Example

```lua
local name, gender, level, classId, raceId, alliance, id, locationId = GetCharacterInfo(1)
