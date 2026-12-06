+++
title = "ConfirmCampaignEntry"
api_version = "101051"
category = "General"
+++

# ConfirmCampaignEntry

Confirms entry into a campaign or a campaign queue request.

## Signature

```lua
ConfirmCampaignEntry(integer campaignId, bool queueAsGroup, bool accept)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to enter or confirm. |
| queueAsGroup | bool | Whether the player is queued as a group. |
| accept | bool | Whether to accept the entry or confirmation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ConfirmCampaignEntry(123, false, true)
