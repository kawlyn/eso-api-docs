+++
title = "GetAnchor"
api_version = "101051"
category = "General"
+++

# GetAnchor

Retrieves the anchor properties of a control at a specific index.

## Signature

```lua
GetAnchor(*integer* _anchorIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| anchorIndex | integer | The index of the anchor to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValidAnchor | bool | True if the anchor is valid. |
| point | AnchorPosition | The anchor point. |
| relativeTo | object | The control relative to which the anchor is set. |
| relativePoint | AnchorPosition | The relative anchor point. |
| offsetX | number | The horizontal offset. |
| offsetY | number | The vertical offset. |
| anchorConstrains | AnchorConstrains | The anchor constrains. |

## Example

```lua
local isValid, point, relTo, relPoint, offsetX, offsetY = control:GetAnchor(0)
