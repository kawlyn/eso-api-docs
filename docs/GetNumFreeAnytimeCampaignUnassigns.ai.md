+++
title = "GetNumFreeAnytimeCampaignUnassigns"
api_version = "101051"
category = "General"
+++

# GetNumFreeAnytimeCampaignUnassigns

Returns the number of free unassigns available for anytime campaigns.

## Signature

```lua
GetNumFreeAnytimeCampaignUnassigns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unassignCount | integer | The number of free unassigns available for anytime campaigns. |

## Example

```lua
local unassignCount = GetNumFreeAnytimeCampaignUnassigns()
if unassignCount == 0 then
    -- Logic to calculate costs
end
