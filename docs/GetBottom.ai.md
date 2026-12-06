+++
title = "GetBottom"
api_version = "101051"
category = "General"
+++

# GetBottom

Returns the Y-coordinate of the bottom edge of the control relative to its parent.

## Signature

```lua
GetBottom()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bottom | number | The Y-coordinate of the bottom edge of the control relative to its parent. |

## Example

```lua
local yOffset = self.description:GetBottom() - controlTop
