+++
title = "GetCampaignQueueState"
api_version = "101051"
category = "General"
+++

# GetCampaignQueueState

Returns the current state of the campaign queue request for a specific campaign and queue type.

## Signature

```lua
GetCampaignQueueState(integer campaignId, bool queueAsGroup)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |
| queueAsGroup | bool | Whether to check the state for a group queue. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentState | [CampaignQueueRequestStateType|#CampaignQueueRequestStateType] | The current state of the campaign queue request. |

## Example

```lua
local campaignId = 1
local isGroup = false
local state = GetCampaignQueueState(campaignId, isGroup)
if state == CAMPAIGN_QUEUE_REQUEST_STATE_CONFIRMING then
    -- Logic to handle confirming state
end
