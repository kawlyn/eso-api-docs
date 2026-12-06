+++
title = "GetNameForDisplayAtIndex"
api_version = "101051"
category = "General"
+++

# GetNameForDisplayAtIndex

Returns the display name for the specified display index.

## Signature

```lua
GetNameForDisplayAtIndex(*luaindex* _displayIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayIndex | luaindex | The index of the display to retrieve the name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The display name. |

## Example

```lua
local name = GetNameForDisplayAtIndex(displayIndex)
