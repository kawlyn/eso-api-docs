+++
title = "GetTimedActivityDescription"
api_version = "101051"
category = "General"
+++

# GetTimedActivityDescription

Returns the description string for a timed activity based on its index.

## Signature

```lua
GetTimedActivityDescription(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityDescription | string | The description string of the timed activity. |

## Example

```lua
local description = GetTimedActivityDescription(index)
