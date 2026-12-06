+++
title = "GetRemainingCooldownForRoleSwapMs"
api_version = "101051"
category = "General"
+++

# GetRemainingCooldownForRoleSwapMs

Returns the remaining cooldown time in milliseconds for the role swap action.

## Signature

```lua
GetRemainingCooldownForRoleSwapMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownRemaining | integer | The remaining cooldown time in milliseconds. |

## Example

```lua
local seconds = GetRemainingCooldownForRoleSwapMs() / 1000
