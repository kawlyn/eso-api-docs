+++
title = "GetCampaignReassignInitialCooldown"
api_version = "101051"
category = "General"
+++

# GetCampaignReassignInitialCooldown

Returns the initial cooldown time in seconds required to reassign a campaign home.

## Signature

```lua
GetCampaignReassignInitialCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownSeconds | integer | The initial cooldown time in seconds for reassigning a campaign home. |

## Example

```lua
local cooldown = GetCampaignReassignInitialCooldown()
print("Cooldown: " .. cooldown .. " seconds")
