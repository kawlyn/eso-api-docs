+++
title = "GetUIMouseDeltas"
api_version = "101051"
category = "General"
+++

# GetUIMouseDeltas

Returns the horizontal and vertical mouse movement deltas since the last frame.

## Signature

```lua
GetUIMouseDeltas()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaX | number | The horizontal mouse movement delta since the last frame. |
| deltaY | number | The vertical mouse movement delta since the last frame. |

## Example

```lua
local deltaX, deltaY = GetUIMouseDeltas()
if deltaX ~= 0 or deltaY ~= 0 then
    -- Apply movement to a virtual cursor
end
