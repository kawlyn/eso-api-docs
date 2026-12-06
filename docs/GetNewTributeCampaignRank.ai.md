+++
title = "GetNewTributeCampaignRank"
api_version = "101051"
category = "General"
+++

# GetNewTributeCampaignRank

Returns the player's new Tribute Campaign rank after a match, which may skip tiers.

## Signature

```lua
GetNewTributeCampaignRank()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newTributeCampaignRank | TributeTier | The player's new Tribute Campaign rank after a match. |

## Example

```lua
local playerRankNew = GetNewTributeCampaignRank()
