+++
title = "GetNumFreeAnytimeCampaignReassigns"
api_version = "101051"
category = "General"
+++

# GetNumFreeAnytimeCampaignReassigns

Returns the number of free anytime campaign reassigns available.

## Signature

```lua
GetNumFreeAnytimeCampaignReassigns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reassignCount | integer | The number of free anytime campaign reassigns available. |

## Example

```lua
if GetNumFreeAnytimeCampaignReassigns() == 0 then
    endCampaignNowCost = GetCampaignReassignCost(CAMPAIGN_REASSIGN_TYPE_IMMEDIATE)
end
