+++
title = "GetCampaignReassignCooldown"
api_version = "101051"
category = "General"
+++

# GetCampaignReassignCooldown

Returns the remaining cooldown time in seconds for reassigning a campaign home.

## Signature

```lua
GetCampaignReassignCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownSeconds | integer | The remaining cooldown time in seconds for reassigning a campaign home. |

## Example

```lua
local timeLeft = GetCampaignReassignCooldown()
if timeLeft <= 0 then
    -- Proceed with reassignment logic
end
