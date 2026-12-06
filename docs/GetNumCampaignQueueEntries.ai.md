+++
title = "GetNumCampaignQueueEntries"
api_version = "101051"
category = "General"
+++

# GetNumCampaignQueueEntries

Returns the number of entries currently in the campaign queue.

## Signature

```lua
GetNumCampaignQueueEntries()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| entryCount | integer | Returns the number of campaign queue entries. |

## Example

```lua
for i = 1, GetNumCampaignQueueEntries() do
    local campaignId, isGroup = GetCampaignQueueEntry(i)
    -- Process campaign queue entry
end
