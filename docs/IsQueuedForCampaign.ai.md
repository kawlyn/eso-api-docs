+++
title = "IsQueuedForCampaign"
api_version = "101051"
category = "General"
+++

# IsQueuedForCampaign

Checks if the player is currently queued for the specified campaign.

## Signature

```lua
IsQueuedForCampaign(campaignId, queueAsGroup)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |
| queueAsGroup | bool | Whether to check if queued as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isQueued | bool | True if the player is queued for the campaign, false otherwise. |

## Example

```lua
local isQueued = IsQueuedForCampaign(data.id, data.isGroup)
