+++
title = "GetTranslateDeltas"
api_version = "101051"
category = "General"
+++

# GetTranslateDeltas

Returns the translation deltas for the animation timeline.

## Signature

```lua
GetTranslateDeltas()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaX | number | The X-axis translation delta. |
| deltaY | number | The Y-axis translation delta. |

## Example

```lua
local deltaX, deltaY = animation:GetTranslateDeltas()
