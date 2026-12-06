+++
title = "CanCampaignBeAllianceLocked"
api_version = "101051"
category = "General"
+++

# CanCampaignBeAllianceLocked

Checks whether a specific campaign can be locked to an alliance.

## Signature

```lua
CanCampaignBeAllianceLocked(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canCampaignBeAllianceLocked | bool | True if the campaign can be locked to an alliance, false otherwise. |

## Example

```lua
local canLock = CanCampaignBeAllianceLocked(campaignId)
