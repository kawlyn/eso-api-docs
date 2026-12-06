+++
title = "GetTimedActivityProgress"
api_version = "101051"
category = "General"
+++

# GetTimedActivityProgress

Returns the progress of a timed activity based on the provided index.

## Signature

```lua
GetTimedActivityProgress(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | integer | The current progress of the timed activity. |

## Example

```lua
local progress = GetTimedActivityProgress(index)
