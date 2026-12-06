+++
title = "ClaimTimedActivityReward"
api_version = "101051"
category = "General"
+++

# ClaimTimedActivityReward

Claims the reward for a timed activity.

## Signature

```lua
ClaimTimedActivityReward(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity to claim the reward for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local timedActivityIndex = 1
ClaimTimedActivityReward(timedActivityIndex)
