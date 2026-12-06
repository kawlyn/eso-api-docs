+++
title = "GetCurrentBattlegroundState"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundState

Returns the current state of the battleground.

## Signature

```lua
GetCurrentBattlegroundState()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | BattlegroundState | The current state of the battleground. |

## Example

```lua
local battlegroundState = GetCurrentBattlegroundState()
if battlegroundState == BATTLEGROUND_STATE_RUNNING then
    -- Logic for when the battleground is running
end
