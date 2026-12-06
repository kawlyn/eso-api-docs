+++
title = "GetCampaignUnassignCooldown"
api_version = "101051"
category = "General"
+++

# GetCampaignUnassignCooldown

Returns the remaining cooldown time in seconds before a campaign can be unassigned.

## Signature

```lua
GetCampaignUnassignCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownSeconds | integer | The remaining cooldown time in seconds before a campaign can be unassigned. |

## Example

```lua
local timeLeft = GetCampaignUnassignCooldown()
if timeLeft > 0 then
    -- Handle cooldown
end
