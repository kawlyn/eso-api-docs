+++
title = "GetNumFreeEndCampaignReassigns"
api_version = "101051"
category = "General"
+++

# GetNumFreeEndCampaignReassigns

Returns the number of free end campaign reassigns available.

## Signature

```lua
GetNumFreeEndCampaignReassigns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reassignCount | integer | The number of free end campaign reassigns available. |

## Example

```lua
if GetNumFreeEndCampaignReassigns() == 0 then
    endCampaignAfterEndCost = GetCampaignReassignCost(CAMPAIGN_REASSIGN_TYPE_ON_END)
end
