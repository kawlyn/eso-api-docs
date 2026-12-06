+++
title = "IsPlayerGroundTargeting"
api_version = "101051"
category = "General"
+++

# IsPlayerGroundTargeting

Checks if the player is currently aiming a ground-targeted ability.

## Signature

```lua
IsPlayerGroundTargeting()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGroundTargeting | bool | True if the player is currently aiming a ground-targeted ability, otherwise false. |

## Example

```lua
if IsPlayerGroundTargeting() then
    -- Handle ground targeting
end
