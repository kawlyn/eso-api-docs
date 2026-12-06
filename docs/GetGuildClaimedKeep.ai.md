+++
title = "GetGuildClaimedKeep"
api_version = "101051"
category = "Guilds"
+++

# GetGuildClaimedKeep

Returns the ID of the keep claimed by the specified guild and the campaign ID associated with that keep.

## Signature

```lua
GetGuildClaimedKeep(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| claimedKeepId | integer | The ID of the keep claimed by the guild. |
| claimedKeepCampaignId | integer | The campaign ID associated with the claimed keep. |

## Example

```lua
local keepId, campaignId = GetGuildClaimedKeep(guildId)
