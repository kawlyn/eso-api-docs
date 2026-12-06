+++
title = "DoesPlayerMeetCampaignRequirements"
api_version = "101051"
category = "General"
+++

# DoesPlayerMeetCampaignRequirements

Checks if the player meets the requirements to join the specified campaign.

## Signature

```lua
DoesPlayerMeetCampaignRequirements(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| meetsJoiningRequirements | bool | True if the player meets the requirements to join the campaign, otherwise false. |

## Example

```lua
local meetsRequirements = DoesPlayerMeetCampaignRequirements(12345)
