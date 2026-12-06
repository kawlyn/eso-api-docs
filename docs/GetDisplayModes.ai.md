+++
title = "GetDisplayModes"
api_version = "101051"
category = "General"
+++

# GetDisplayModes

Returns the width and height of the display mode for the specified display index.

## Signature

```lua
GetDisplayModes(*luaindex* _displayIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayIndex | luaindex | The index of the display to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| width | integer | The width of the display mode. |
| height | integer | The height of the display mode. |

## Example

```lua
local displayIndex = 1
local width, height = GetDisplayModes(displayIndex)
