+++
title = "GetLocalPlayerBattlegroundLivesRemaining"
api_version = "101051"
category = "General"
+++

# GetLocalPlayerBattlegroundLivesRemaining

Returns the number of lives remaining for the local player in the current battleground.

## Signature

```lua
GetLocalPlayerBattlegroundLivesRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLives | integer | The number of lives remaining for the local player in the current battleground. |

## Example

```lua
local currentBattlegroundId = GetCurrentBattlegroundId()
if DoesBattlegroundHaveLimitedPlayerLives(currentBattlegroundId) then
    if GetLocalPlayerBattlegroundLivesRemaining() == 0 then
        -- Handle zero lives scenario
    end
end
