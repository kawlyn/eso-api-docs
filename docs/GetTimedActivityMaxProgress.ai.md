+++
title = "GetTimedActivityMaxProgress"
api_version = "101051"
category = "General"
+++

# GetTimedActivityMaxProgress

Returns the maximum progress value for a timed activity given its index.

## Signature

```lua
GetTimedActivityMaxProgress(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxProgress | integer | The maximum progress value for the timed activity. |

## Example

```lua
local maxProgress = GetTimedActivityMaxProgress(1)
