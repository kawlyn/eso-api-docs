+++
title = "GetLFGCooldownTimeRemainingSeconds"
api_version = "101051"
category = "General"
+++

# GetLFGCooldownTimeRemainingSeconds

Returns the remaining time in seconds for a specific LFG cooldown type.

## Signature

```lua
GetLFGCooldownTimeRemainingSeconds(cooldownType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownType | [LFGCooldownType|#LFGCooldownType] | The type of LFG cooldown to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingSeconds | integer | The remaining time in seconds for the cooldown. Returns 0 if the cooldown is not active. |

## Example

```lua
local cooldownType = LFGCooldownType.Dungeon
local timeRemaining = GetLFGCooldownTimeRemainingSeconds(cooldownType)
if timeRemaining > 0 then
    d("Cooldown active for " .. timeRemaining .. " seconds")
end
