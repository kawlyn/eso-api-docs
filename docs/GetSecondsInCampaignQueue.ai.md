+++
title = "GetSecondsInCampaignQueue"
api_version = "101051"
category = "General"
+++

# GetSecondsInCampaignQueue

Returns the number of seconds spent waiting in a campaign queue.

## Signature

```lua
GetSecondsInCampaignQueue(*integer* _campaignId_, *bool* _queueAsGroup_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |
| queueAsGroup | bool | Whether the player is queued as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeInQueueInSeconds | integer | The number of seconds spent in the queue. |

## Example

```lua
local timeElapsed = GetSecondsInCampaignQueue(data.id, data.isGroup)
