+++
title = "GetSecondsUntilCampaignStart"
api_version = "101051"
category = "General"
+++

# GetSecondsUntilCampaignStart

Returns the number of seconds remaining until the specified campaign starts.

## Signature

```lua
GetSecondsUntilCampaignStart(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| seconds | integer | The number of seconds until the campaign starts. |

## Example

```lua
local seconds = GetSecondsUntilCampaignStart(12345)
