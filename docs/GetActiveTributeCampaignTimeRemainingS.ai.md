+++
title = "GetActiveTributeCampaignTimeRemainingS"
api_version = "101051"
category = "General"
+++

# GetActiveTributeCampaignTimeRemainingS

Returns the remaining time in seconds for the active Tribute campaign.

## Signature

```lua
GetActiveTributeCampaignTimeRemainingS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The remaining time in seconds for the active Tribute campaign. |

## Example

```lua
local remainingTimeS = GetActiveTributeCampaignTimeRemainingS()
if remainingTimeS <= ZO_ONE_MINUTE_IN_SECONDS then
    print("Less than one minute remaining")
else
    print("More than one minute remaining")
end
