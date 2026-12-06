+++
title = "SetOverscanOffsets"
api_version = "101051"
category = "General"
+++

# SetOverscanOffsets

Sets the overscan offsets for the game window.

## Signature

```lua
SetOverscanOffsets(*integer* _offsetX_, *integer* _offsetY_, *integer* _offsetWidth_, *integer* _offsetHeight_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetX | integer | Sets the horizontal offset. |
| offsetY | integer | Sets the vertical offset. |
| offsetWidth | integer | Sets the width offset. |
| offsetHeight | integer | Sets the height offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetOverscanOffsets(0, 0, 0, 0)
