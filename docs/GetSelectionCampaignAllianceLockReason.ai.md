+++
title = "GetSelectionCampaignAllianceLockReason"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignAllianceLockReason

Returns the reason why a specific campaign is locked to an alliance.

## Signature

```lua
GetSelectionCampaignAllianceLockReason(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allianceLockReason | [CampaignAllianceLockReason] | The reason why the campaign is locked to an alliance. |

## Example

```lua
local reason = GetSelectionCampaignAllianceLockReason(1)
