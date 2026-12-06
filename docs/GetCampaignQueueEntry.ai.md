+++
title = "GetCampaignQueueEntry"
api_version = "101051"
category = "General"
+++

# GetCampaignQueueEntry

Retrieves the campaign ID and group queue status for a specific entry index in the campaign queue.

## Signature

```lua
GetCampaignQueueEntry(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the campaign queue entry to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign associated with the entry. |
| queueAsGroup | bool | True if the entry is queued as a group, otherwise false. |

## Example

```lua
for i = 1, GetNumCampaignQueueEntries() do
    local campaignId, queueAsGroup = GetCampaignQueueEntry(i)
    local currentState = GetCampaignQueueState(campaignId, queueAsGroup)
end
