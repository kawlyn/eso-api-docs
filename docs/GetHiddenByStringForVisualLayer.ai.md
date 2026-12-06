+++
title = "GetHiddenByStringForVisualLayer"
api_version = "101051"
category = "General"
+++

# GetHiddenByStringForVisualLayer

Returns a localized string describing why a specific visual layer is hidden.

## Signature

```lua
GetHiddenByStringForVisualLayer(visualLayer)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| visualLayer | VisualLayer | The visual layer to check for hidden status. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hiddenByString | string | The localized string indicating the reason the visual layer is hidden. |

## Example

```lua
local highestPriorityVisualLayerThatIsShowing = VISUAL_LAYER_OVERLAY
local hiddenReason = GetHiddenByStringForVisualLayer(highestPriorityVisualLayerThatIsShowing)
print(hiddenReason)
