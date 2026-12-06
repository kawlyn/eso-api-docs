+++
title = "GetCampaignEmperorInfo"
api_version = "101051"
category = "General"
+++

# GetCampaignEmperorInfo

Returns information about the current emperor of a specific campaign, including the alliance, character name, and display name.

## Signature

```lua
GetCampaignEmperorInfo(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| emperorAlliance | [Alliance|#Alliance] | The alliance of the campaign emperor. |
| emperorCharacterName | string | The character name of the campaign emperor. |
| emperorDisplayName | string | The display name of the campaign emperor. |

## Example

```lua
local alliance, characterName, displayName = GetCampaignEmperorInfo(campaignId)
if alliance ~= nil then
    -- Logic to handle emperor info
end
