+++
title = "GetBattlegroundNumTeams"
api_version = "101051"
category = "General"
+++

# GetBattlegroundNumTeams

Returns the number of teams participating in the specified battleground.

## Signature

```lua
GetBattlegroundNumTeams(integer battlegroundId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTeams | integer | The number of teams in the battleground. |

## Example

```lua
local numTeams = GetBattlegroundNumTeams(GetCurrentBattlegroundId())
for positionedTeamIndex = 1, numTeams do
    -- Logic to process teams
end
