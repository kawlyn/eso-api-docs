+++
title = "GetScrollOffsets"
api_version = "101051"
category = "General"
+++

# GetScrollOffsets

Gets the current horizontal and vertical scroll offsets of a scroll control.

## Signature

```lua
GetScrollOffsets()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| horizontal | number | The current horizontal scroll offset. |
| vertical | number | The current vertical scroll offset. |

## Example

```lua
local horizontal, vertical = scrollControl:GetScrollOffsets()
