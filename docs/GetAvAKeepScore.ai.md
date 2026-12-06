+++
title = "GetAvAKeepScore"
api_version = "101051"
category = "General"
+++

# GetAvAKeepScore

Retrieves the score and status of keeps for a specific campaign and alliance.

## Signature

```lua
GetAvAKeepScore(campaignId, alliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | integer | The alliance ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAllianceHoldingAllNativeKeeps | bool | A boolean indicating if the alliance holds all native keeps. |
| numEnemyKeepsThisAllianceHolds | integer | The number of enemy keeps held by the alliance. |
| numNativeKeepsThisAllianceHolds | integer | The number of native keeps held by the alliance. |
| totalNativeKeepsInThisAlliancesArea | integer | The total number of native keeps in the alliance's area. |
| numEdgeKeepBonusesActive | integer | The number of edge keep bonuses currently active. |

## Example

```lua
local _, _, numHomeKeepsHeld = GetAvAKeepScore(campaignId, GetUnitAlliance("player"))
