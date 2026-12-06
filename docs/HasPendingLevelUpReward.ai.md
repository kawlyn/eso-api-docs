+++
title = "HasPendingLevelUpReward"
api_version = "101051"
category = "General"
+++

# HasPendingLevelUpReward

Checks if the player has a pending level-up reward to claim.

## Signature

```lua
HasPendingLevelUpReward()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPendingReward | bool | True if the player has a pending level-up reward; otherwise, false. |

## Example

```lua
if HasPendingLevelUpReward() then
    OnLevelUpRewardUpdated()
end
