+++
title = "RerollTimedActivity"
api_version = "101051"
category = "General"
+++

# RerollTimedActivity

Rerolls a timed activity based on the provided index and returns the result of the reroll attempt.

## Signature

```lua
RerollTimedActivity(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity to reroll. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [TamrielTomeChallengeRerollResult|#TamrielTomeChallengeRerollResult] | The result of the reroll attempt. |

## Example

```lua
local index = 1
local result = RerollTimedActivity(index)
