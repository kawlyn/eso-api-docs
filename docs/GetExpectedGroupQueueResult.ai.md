+++
title = "GetExpectedGroupQueueResult"
api_version = "101051"
category = "Group & Instance"
+++

# GetExpectedGroupQueueResult

Returns the result of a group queue attempt for a campaign, indicating whether the queue was successful or if the player is ineligible.

## Signature

```lua
GetExpectedGroupQueueResult()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| queueForCampaignResult | QueueForCampaignResponseType | The result of the group queue attempt. If the result is not success, the queue button is typically disabled. |

## Example

```lua
local groupQueueResult = GetExpectedGroupQueueResult()
if groupQueueResult ~= QUEUE_FOR_CAMPAIGN_RESULT_SUCCESS then
    local BUTTON_DISABLED = false
    local anchorTo = dialog.groupQueueButton.label
    local tooltipText = GetString("SI_QUEUEFORCAMPAIGNRESPONSETYPE", groupQueueResult)
end
