+++
title = "IsActiveWorldStarterWorld"
api_version = "101051"
category = "General"
+++

# IsActiveWorldStarterWorld

Checks if the player is currently in a starter world.

## Signature

```lua
IsActiveWorldStarterWorld()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isStarterWorld | bool | Indicates whether the current world is a starter world. |

## Example

```lua
if GetDailyLoginClaimableRewardIndex() and not IsActiveWorldStarterWorld() then
    self:AddNotification()
end
