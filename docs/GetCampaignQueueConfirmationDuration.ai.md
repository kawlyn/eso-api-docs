+++
title = "GetCampaignQueueConfirmationDuration"
api_version = "101051"
category = "General"
+++

# GetCampaignQueueConfirmationDuration

Returns the duration in seconds for which a campaign queue confirmation is valid.

## Signature

```lua
GetCampaignQueueConfirmationDuration()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSeconds | integer | Returns the duration in seconds for which a campaign queue confirmation is valid. |

## Example

```lua
local confirmDuration = GetCampaignQueueConfirmationDuration()
