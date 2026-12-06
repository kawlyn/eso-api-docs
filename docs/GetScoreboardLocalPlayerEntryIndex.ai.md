+++
title = "GetScoreboardLocalPlayerEntryIndex"
api_version = "101051"
category = "General"
+++

# GetScoreboardLocalPlayerEntryIndex

Retrieves the index of the local player's entry in the scoreboard.

## Signature

```lua
GetScoreboardLocalPlayerEntryIndex(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerIndex | luaindex | None |

## Example

```lua
local playerIndex = GetScoreboardLocalPlayerEntryIndex()
