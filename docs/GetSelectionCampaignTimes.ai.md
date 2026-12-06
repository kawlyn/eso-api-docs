+++
title = "GetSelectionCampaignTimes"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignTimes

Returns the time remaining in seconds until the selected campaign starts and ends.

## Signature

```lua
GetSelectionCampaignTimes(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilCampaignStart | integer | Seconds remaining until the campaign starts. |
| secondsUntilCampaignEnd | integer | Seconds remaining until the campaign ends. |

## Example

```lua
local secondsUntilStart, secondsUntilEnd = GetSelectionCampaignTimes(1)
