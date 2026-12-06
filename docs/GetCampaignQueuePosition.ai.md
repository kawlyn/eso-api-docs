+++
title = "GetCampaignQueuePosition"
api_version = "101051"
category = "General"
+++

# GetCampaignQueuePosition

Returns the current position of the player in the campaign queue.

## Signature

```lua
GetCampaignQueuePosition(*integer* _campaignId_, *bool* _queueAsGroup_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| queueAsGroup | bool | Whether the player is queuing as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| queuePosition | integer | The current position in the campaign queue. |

## Example

```lua
local positionInQueue = GetCampaignQueuePosition(campaignId, queueAsGroup)
