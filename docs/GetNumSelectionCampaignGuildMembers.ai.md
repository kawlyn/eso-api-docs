+++
title = "GetNumSelectionCampaignGuildMembers"
api_version = "101051"
category = "Guilds"
+++

# GetNumSelectionCampaignGuildMembers

Returns the number of guild members in the selected campaign.

## Signature

```lua
GetNumSelectionCampaignGuildMembers(*luaindex* _campaignIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign selection. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuilds | integer | The number of guild members in the selected campaign. |

## Example

```lua
local count = GetNumSelectionCampaignGuildMembers(1)
