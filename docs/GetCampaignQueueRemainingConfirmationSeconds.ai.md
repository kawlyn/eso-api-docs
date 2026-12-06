+++
title = "GetCampaignQueueRemainingConfirmationSeconds"
api_version = "101051"
category = "General"
+++

# GetCampaignQueueRemainingConfirmationSeconds

Returns the remaining time in seconds for a campaign queue confirmation request.

## Signature

```lua
GetCampaignQueueRemainingConfirmationSeconds(integer campaignId, bool queueAsGroup)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| queueAsGroup | bool | Whether the player is queuing as a group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| confirmationTimeRemainingInSeconds | integer | The remaining time in seconds for the confirmation request. |

## Example

```lua
if state == CAMPAIGN_QUEUE_REQUEST_STATE_CONFIRMING then
    local timeString = ZO_FormatTime(GetCampaignQueueRemainingConfirmationSeconds(id, isGroup), TIME_FORMAT_STYLE_COLONS, TIME_FORMAT_PRECISION_TWELVE_HOUR)
    descriptionText = zo_strformat(SI_CAMPAIGN_BROWSER_READY, timeString)
end
