+++
title = "HousingEditorClipLineSegmentToViewFrustum"
api_version = "101051"
category = "General"
+++

# HousingEditorClipLineSegmentToViewFrustum

Clips a line segment defined by two world coordinates against the view frustum and returns the clipped coordinates.

## Signature

```lua
HousingEditorClipLineSegmentToViewFrustum(*integer* _aWorldX1_, *integer* _aWorldY1_, *integer* _aWorldZ1_, *integer* _aWorldX2_, *integer* _aWorldY2_, *integer* _aWorldZ2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aWorldX1 | integer | World X coordinate of the first point. |
| aWorldY1 | integer | World Y coordinate of the first point. |
| aWorldZ1 | integer | World Z coordinate of the first point. |
| aWorldX2 | integer | World X coordinate of the second point. |
| aWorldY2 | integer | World Y coordinate of the second point. |
| aWorldZ2 | integer | World Z coordinate of the second point. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aClippedWorldX1 | integer | Clipped world X coordinate of the first point. |
| aClippedWorldY1 | integer | Clipped world Y coordinate of the first point. |
| aClippedWorldZ1 | integer | Clipped world Z coordinate of the first point. |
| aClippedWorldX2 | integer | Clipped world X coordinate of the second point. |
| aClippedWorldY2 | integer | Clipped world Y coordinate of the second point. |
| aClippedWorldZ2 | integer | Clipped world Z coordinate of the second point. |

## Example

No examples found in call sites.
