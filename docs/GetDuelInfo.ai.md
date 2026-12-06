+++
title = "GetDuelInfo"
api_version = "101051"
category = "General"
+++

# GetDuelInfo

Retrieves information about the current duel status, including the opponent's details and the time remaining.

## Signature

```lua
GetDuelInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| duelState | [DuelState|#DuelState] | The current state of the duel. |
| partnerCharacterName | string | The name of the duel partner's character. |
| partnerCrossplayDisplayName | string | The crossplay display name of the duel partner. |
| timeRemainingMS | integer | The remaining time in milliseconds for the duel. |
| partnerPlatformDisplayName | string | The platform display name of the duel partner. |

## Example

```lua
local duelState, partnerCharacterName, partnerCrossplayDisplayName, timeRemainingMS, partnerPlatformDisplayName = GetDuelInfo()
