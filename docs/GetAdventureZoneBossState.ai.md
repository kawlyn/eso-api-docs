+++
title = "GetAdventureZoneBossState"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossState

Returns the current state of the specified adventure zone boss.

## Signature

```lua
GetAdventureZoneBossState(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The adventure zone boss to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bossState | AdventureZoneBossState | The state of the boss, such as available or defeated. |

## Example

```lua
local bossState = GetAdventureZoneBossState(boss)
if bossState == ADVENTURE_ZONE_BOSS_STATE_AVAILABLE then
    -- Boss is available
end
