+++
title = "AssignCampaignToPlayer"
api_version = "101051"
category = "General"
+++

# AssignCampaignToPlayer

Assigns a campaign to the player with an optional reassignment behavior when the campaign ends.

## Signature

```lua
function AssignCampaignToPlayer(campaignId, reassignOnEnd)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to assign. |
| reassignOnEnd | [CampaignReassignmentRequestType|#CampaignReassignmentRequestType] | The reassignment behavior when the campaign ends. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Example

```lua
-- Assign campaign immediately when current campaign ends
AssignCampaignToPlayer(123, CAMPAIGN_REASSIGN_TYPE_ON_END)

-- Assign campaign and reassign immediately if possible
AssignCampaignToPlayer(123, CAMPAIGN_REASSIGN_TYPE_IMMEDIATE)
