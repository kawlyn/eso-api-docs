+++
title = "LeaveCampaignQueue"
api_version = "101051"
category = "General"
+++

# LeaveCampaignQueue

Removes the player from the specified campaign queue.

## Signature

```lua
LeaveCampaignQueue(integer campaignId, bool queueAsGroup)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to leave the queue for. |
| queueAsGroup | bool | Whether the player is queued as part of a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
LeaveCampaignQueue(queueData.id, queueData.isGroup)
