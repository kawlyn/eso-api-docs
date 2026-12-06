+++
title = "GetTimedActivityDifficulty"
api_version = "101051"
category = "General"
+++

# GetTimedActivityDifficulty

Returns the difficulty of a timed activity based on the provided index.

## Signature

```lua
GetTimedActivityDifficulty(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| difficulty | TimedActivityDifficulty | The difficulty of the timed activity. |

## Example

```lua
local difficulty = GetTimedActivityDifficulty(1)
print(difficulty)
