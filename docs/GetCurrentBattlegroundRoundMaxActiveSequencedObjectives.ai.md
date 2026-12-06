+++
title = "GetCurrentBattlegroundRoundMaxActiveSequencedObjectives"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundRoundMaxActiveSequencedObjectives

Returns the maximum number of active sequenced objectives for the current battleground round.

## Signature

```lua
GetCurrentBattlegroundRoundMaxActiveSequencedObjectives(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | The index of the battleground round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxActiveSequencedObjectives | integer | The maximum number of active sequenced objectives. |

## Example

```lua
local maxSequencedObjectives = GetCurrentBattlegroundRoundMaxActiveSequencedObjectives()
if maxSequencedObjectives > 0 then
    -- Logic to handle objectives
end
