+++
title = "GetTrackedPromotionalEventActivityInfo"
api_version = "101051"
category = "General"
+++

# GetTrackedPromotionalEventActivityInfo

Returns the campaign key and activity index of the currently tracked promotional event activity.

## Signature

```lua
GetTrackedPromotionalEventActivityInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key of the tracked promotional event activity. |
| activityIndex | luaindex | The index of the tracked promotional event activity. |

## Example

```lua
local campaignKey, activityIndex = GetTrackedPromotionalEventActivityInfo()
if campaignKey and activityIndex then
    print("Tracked activity is in campaign: " .. campaignKey .. " at index: " .. activityIndex)
end
