+++
title = "GetSecondsUntilCampaignEnd"
api_version = "101051"
category = "General"
+++

# GetSecondsUntilCampaignEnd

Returns the number of seconds remaining until the specified campaign ends.

## Signature

```lua
GetSecondsUntilCampaignEnd(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| seconds | integer | The number of seconds remaining until the campaign ends. |

## Example

```lua
local secsUntilEnd = GetSecondsUntilCampaignEnd(self.campaignId)
