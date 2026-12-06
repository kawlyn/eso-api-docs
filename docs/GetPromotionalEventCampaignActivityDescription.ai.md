+++
title = "GetPromotionalEventCampaignActivityDescription"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignActivityDescription

Returns the description text for a specific promotional event campaign activity based on the provided campaign key and activity index.

## Signature

```lua
GetPromotionalEventCampaignActivityDescription(id64 campaignKey, luaindex activityIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key. |
| activityIndex | luaindex | The index of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the activity. |

## Example

```lua
local description = GetPromotionalEventCampaignActivityDescription(campaignKey, activityIndex)
