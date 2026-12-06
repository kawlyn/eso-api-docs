+++
title = "AnchorToBaseline"
api_version = "101051"
category = "General"
+++

# AnchorToBaseline

Anchors a control to the baseline of another control, allowing for a horizontal offset and a specific side anchor.

## Signature

```lua
AnchorToBaseline(*object* _toLabel_, *layout_measurement* _offsetX_, *[AnchorPosition|#AnchorPosition]* _anchorSide_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| toLabel | object | The control to anchor to. |
| offsetX | layout_measurement | The horizontal offset from the baseline. |
| anchorSide | [AnchorPosition|#AnchorPosition] | The side of the target control to anchor to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:AnchorToBaseline(targetControl, 10, LEFT)
