+++
title = "GetDeathInfo"
api_version = "101051"
category = "General"
+++

# GetDeathInfo

Retrieves death-related information for the player, including revive timers, death type flags, and soul gem availability.

## Signature

```lua
GetDeathInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeUntilRevive | integer | Time remaining until the player can revive. |
| timeUntilAutoRelease | integer | Time remaining until the player is automatically released. |
| corpseSummonTime | integer | Time required to summon the corpse. |
| isPenaltyTooHighToRevive | bool | True if the death penalty is too high to revive. |
| encounterIsInProgress | bool | True if a combat encounter is currently in progress. |
| isAVADeath | bool | True if the death occurred in Alliance Vanguards. |
| isBattleGroundDeath | bool | True if the death occurred in a Battleground. |
| isReleaseOnly | bool | True if the death is a release-only situation. |
| soulGemAvailable | bool | True if a soul gem is available. |
| freeRevive | bool | True if a free revive is available. |
| isRaidDeath | bool | True if the death occurred in a raid. |
| deprecatedParam | bool | Deprecated parameter. |
| cyclicRespawnQueueDuration | integer | Duration of the cyclic respawn queue. |
| cyclicRespawnQueueTimeLeft | integer | Time left in the cyclic respawn queue. |

## Example

```lua
local soulGemAvailable, freeRevive = select(9, GetDeathInfo())
if freeRevive and not inReviveCounterRaid then
    hereButton:SetEnabled(true)
end
