+++
title = "GetActivePromotionalEventCampaignKey"
api_version = "101051"
category = "General"
+++

# GetActivePromotionalEventCampaignKey

Returns the campaign key for the active promotional event campaign at the specified index.

## Signature

```lua
GetActivePromotionalEventCampaignKey(*luaindex* _campaignIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the active promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key for the active promotional event campaign. |

## Example

```lua
local numCampaigns = GetNumActivePromotionalEventCampaigns()
for i = 1, numCampaigns do
    local campaignKey = GetActivePromotionalEventCampaignKey(i)
    print(campaignKey)
end
