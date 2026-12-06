+++
title = "GetNumActivePromotionalEventCampaigns"
api_version = "101051"
category = "General"
+++

# GetNumActivePromotionalEventCampaigns

Returns the number of currently active promotional event campaigns.

## Signature

```lua
GetNumActivePromotionalEventCampaigns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActiveCampaigns | integer | The number of currently active promotional event campaigns. |

## Example

```lua
local numCampaigns = GetNumActivePromotionalEventCampaigns()
for i = 1, numCampaigns do
    local campaignKey = GetActivePromotionalEventCampaignKey(i)
    -- Process campaign
end
