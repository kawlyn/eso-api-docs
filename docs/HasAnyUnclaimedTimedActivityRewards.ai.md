+++
title = "HasAnyUnclaimedTimedActivityRewards"
api_version = "101051"
category = "General"
+++

# HasAnyUnclaimedTimedActivityRewards

Checks if the player has any unclaimed rewards from timed activities.

## Signature

```lua
HasAnyUnclaimedTimedActivityRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasUnclaimedRewards | bool | True if the player has unclaimed rewards, false otherwise. |

## Example

```lua
local hasRewards = HasAnyUnclaimedTimedActivityRewards()
