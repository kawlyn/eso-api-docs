+++
title = "HasActiveCampaignStarted"
api_version = "101051"
category = "General"
+++

# HasActiveCampaignStarted

Checks whether the active campaign has started to determine if tribute season data should be displayed or if related buttons should be enabled.

## Signature

```lua
HasActiveCampaignStarted()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasStarted | bool | True if the active campaign has started, false otherwise. |

## Example

```lua
if HasActiveCampaignStarted() then
    self.viewRewardsButton:SetEnabled(true)
end
