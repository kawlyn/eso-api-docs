+++
title = "QueueForCampaign"
api_version = "101051"
category = "General"
+++

# QueueForCampaign

Queues the player for a specific campaign, optionally as a group.

## Signature

```lua
QueueForCampaign(*integer* _campaignId_, *bool* _queueAsGroup_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to queue for. |
| queueAsGroup | bool | Whether to queue as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isGroup = true
QueueForCampaign(campaignData.id, isGroup)
