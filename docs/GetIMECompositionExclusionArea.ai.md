+++
title = "GetIMECompositionExclusionArea"
api_version = "101051"
category = "General"
+++

# GetIMECompositionExclusionArea

Returns the exclusion area around the edit control for IME composition.

## Signature

```lua
function GetIMECompositionExclusionArea()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| leftControlSpace | number | The space to exclude on the left side. |
| topControlSpace | number | The space to exclude on the top side. |
| rightControlSpace | number | The space to exclude on the right side. |
| bottomControlSpace | number | The space to exclude on the bottom side. |

## Example

```lua
local leftControlSpace, topControlSpace, rightControlSpace, bottomControlSpace = editControl:GetIMECompositionExclusionArea()
