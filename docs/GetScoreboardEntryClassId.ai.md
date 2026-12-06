+++
title = "GetScoreboardEntryClassId"
api_version = "101051"
category = "General"
+++

# GetScoreboardEntryClassId

Retrieves the class ID for a specific entry in the scoreboard, optionally filtered by a round index.

## Signature

```lua
GetScoreboardEntryClassId(luaindex entryIndex, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the entry in the scoreboard. |
| roundIndex | luaindex:nilable | The index of the round, if applicable. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The integer ID of the class associated with the entry. |

## Example

```lua
local classId = GetScoreboardEntryClassId(entryIndex, roundIndex)
local classIcon = ZO_GetPlatformClassIcon(classId)
