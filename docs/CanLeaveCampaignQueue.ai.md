+++
title = "CanLeaveCampaignQueue"
api_version = "101051"
category = "General"
+++

# CanLeaveCampaignQueue

Determines if the player can leave the campaign queue for a specific campaign and queue type.

## Signature

```lua
CanLeaveCampaignQueue(campaignId, queueAsGroup)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| queueAsGroup | bool | Whether the player is queued as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [LeaveCampaignQueueResponseType|#LeaveCampaignQueueResponseType] | The result of the check. |

## Example

```lua
local canLeave = CanLeaveCampaignQueue(campaignId, isGroup)
if canLeave == LEAVE_CAMPAIGN_QUEUE_ERROR_NONE then
    -- Logic to leave queue
end
