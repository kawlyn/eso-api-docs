+++
title = "GetSelectionCampaignQueueWaitTime"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignQueueWaitTime

Returns the estimated wait time in seconds for the player to enter the selected campaign.

## Signature

```lua
GetSelectionCampaignQueueWaitTime(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| queueWaitTimeSeconds | integer | The estimated wait time in seconds. |

## Example

```lua
local queueWaitSeconds = GetSelectionCampaignQueueWaitTime(data.selectionIndex)
if queueWaitSeconds > 0 then
    if queueWaitSeconds < 60 then
        queueWaitSeconds = 60
    end
    -- Display queue wait time
end
