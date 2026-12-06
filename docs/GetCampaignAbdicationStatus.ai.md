+++
title = "GetCampaignAbdicationStatus"
api_version = "101051"
category = "General"
+++

# GetCampaignAbdicationStatus

Returns information about the abdication status of a specific campaign, including the alliance, character name, and display name of the character who abdicated.

## Signature

```lua
GetCampaignAbdicationStatus(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abdicatedAlliance | [Alliance] | The alliance of the abdicated character. |
| abdicatedCharacterName | string | The name of the abdicated character. |
| abdicatedDisplayName | string | The display name of the abdicated character. |

## Example

No examples found in call sites.
